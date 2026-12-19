from django.db import transaction
from django.db.models import Q

from registration.models import Registration
from registration.views import extract_reg_no, generate_unique_cert_no

from .models import LeaderboardEntry, Submission


EVALUATED_EXCLUDE_STATUSES = ('PENDING', 'RUNNING', 'DISQUALIFIED')


def sync_contest_registrations(contest):
    """Keep linked Registration contest name and link synchronized after contest edits."""
    return Registration.objects.filter(contest=contest).update(
        Event_Name=contest.Contest_Name,
        contest_link=contest.Contest_Link or '',
    )


def _find_matching_registration(contest, user):
    """Find a Registration record for user in contest by FK or legacy Event_Name."""
    reg_no = extract_reg_no(user.username)
    contest_q = Q(contest=contest) | Q(contest__isnull=True, Event_Name__iexact=contest.Contest_Name)
    user_q = Q(Reg_No__iexact=reg_no)
    if user.email:
        user_q |= Q(Email_id__iexact=user.email)
    return Registration.objects.filter(contest_q).filter(user_q).first()


@transaction.atomic
def recalculate_contest_leaderboard(contest, respect_freeze=False):
    """
    Recompute rank, total_score, problems_solved, and penalty seconds for a contest.
    Designed for both Django Admin actions and teammate judge/leaderboard integration.
    """
    submissions = Submission.objects.filter(contest=contest).exclude(
        status='DISQUALIFIED'
    ).select_related('user', 'problem').order_by('submitted_at', 'id')

    if respect_freeze and contest.freeze_leaderboard_at:
        submissions = submissions.filter(submitted_at__lte=contest.freeze_leaderboard_at)

    per_user = {}
    start_ref = contest.effective_start

    for sub in submissions:
        uid = sub.user_id
        bucket = per_user.setdefault(uid, {
            'user': sub.user,
            'problems': {},
            'submissions_count': 0,
            'last_submission_at': None,
        })
        bucket['submissions_count'] += 1
        bucket['last_submission_at'] = sub.submitted_at

        if sub.status in EVALUATED_EXCLUDE_STATUSES:
            continue

        prob_state = bucket['problems'].setdefault(sub.problem_id, {
            'best_score': 0,
            'solved': False,
            'first_ac_at': None,
        })
        if sub.score > prob_state['best_score']:
            prob_state['best_score'] = sub.score
        if sub.status == 'ACCEPTED':
            prob_state['solved'] = True
            if prob_state['first_ac_at'] is None:
                prob_state['first_ac_at'] = sub.submitted_at

    # Remove stale entries for users with zero remaining non-disqualified submissions
    LeaderboardEntry.objects.filter(contest=contest).exclude(user_id__in=per_user.keys()).delete()

    entries = []
    for uid, data in per_user.items():
        total_score = sum(p['best_score'] for p in data['problems'].values())
        problems_solved = sum(1 for p in data['problems'].values() if p['solved'])
        total_penalty_seconds = 0
        for p in data['problems'].values():
            if p['solved'] and p['first_ac_at'] and start_ref:
                total_penalty_seconds += max(0, int((p['first_ac_at'] - start_ref).total_seconds()))

        reg = _find_matching_registration(contest, data['user'])
        reg_no = (reg.Reg_No if reg and reg.Reg_No else extract_reg_no(data['user'].username))[:20]

        entry, _ = LeaderboardEntry.objects.update_or_create(
            contest=contest,
            user=data['user'],
            defaults={
                'reg_no': reg_no,
                'total_score': total_score,
                'problems_solved': problems_solved,
                'total_penalty_seconds': total_penalty_seconds,
                'submissions_count': data['submissions_count'],
                'last_submission_at': data['last_submission_at'],
            },
        )
        entries.append(entry)

    entries.sort(
        key=lambda e: (
            -e.total_score,
            -e.problems_solved,
            e.total_penalty_seconds,
            e.last_submission_at.timestamp() if e.last_submission_at else float('inf'),
            e.user_id,
        )
    )

    for idx, entry in enumerate(entries, start=1):
        if entry.rank != idx:
            entry.rank = idx
            entry.save(update_fields=['rank'])

    return len(entries)


@transaction.atomic
def sync_leaderboard_to_registrations(contest):
    """
    Propagate solved problem counts, attendance, and certificate IDs to Registration records.
    """
    updated = 0
    entries = LeaderboardEntry.objects.filter(contest=contest).select_related('user')
    for entry in entries:
        reg = _find_matching_registration(contest, entry.user)
        if not reg:
            continue
        changed_fields = []
        if reg.contest_id is None:
            reg.contest = contest
            changed_fields.append('contest')
        if reg.problem_solved != entry.problems_solved:
            reg.problem_solved = entry.problems_solved
            changed_fields.append('problem_solved')
        if entry.submissions_count > 0 and not reg.Attendance:
            reg.Attendance = True
            changed_fields.append('Attendance')
        if reg.Attendance and not reg.Certificate_No:
            reg.Certificate_No = generate_unique_cert_no(reg.Reg_No, reg.Event_Name)
            changed_fields.append('Certificate_No')
        if changed_fields:
            reg.save(update_fields=changed_fields)
            updated += 1
    return updated
