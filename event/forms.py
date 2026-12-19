from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Contest, ProblemStarterCode


DATETIME_INPUT_FORMATS = ['%Y-%m-%dT%H:%M', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M']
VALID_LANGUAGE_CODES = {code for code, _ in ProblemStarterCode.LANGUAGE_CHOICES}


def _datetime_widget():
    return forms.DateTimeInput(
        attrs={'type': 'datetime-local', 'class': 'form-control'},
        format='%Y-%m-%dT%H:%M',
    )


class ContestManageForm(forms.ModelForm):
    """Form for admins and club coordinators to create or edit contests."""

    Contest_Date = forms.DateTimeField(
        required=False,
        label="Display / Listing Date",
        widget=_datetime_widget(),
        input_formats=DATETIME_INPUT_FORMATS,
        help_text="Defaults to Start Time if left blank.",
    )
    start_time = forms.DateTimeField(
        required=False,
        label="Start Time",
        widget=_datetime_widget(),
        input_formats=DATETIME_INPUT_FORMATS,
    )
    end_time = forms.DateTimeField(
        required=False,
        label="End Time",
        widget=_datetime_widget(),
        input_formats=DATETIME_INPUT_FORMATS,
    )
    registration_deadline = forms.DateTimeField(
        required=False,
        label="Registration Deadline",
        widget=_datetime_widget(),
        input_formats=DATETIME_INPUT_FORMATS,
    )
    freeze_leaderboard_at = forms.DateTimeField(
        required=False,
        label="Freeze Leaderboard At",
        widget=_datetime_widget(),
        input_formats=DATETIME_INPUT_FORMATS,
        help_text="Optional time after which public standings stop updating.",
    )
    allowed_languages = forms.CharField(
        required=False,
        initial='python,cpp,c,java',
        label="Allowed Languages",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'python,cpp,c,java',
        }),
        help_text="Comma-separated language codes allowed for submissions (python, cpp, c, java).",
    )

    class Meta:
        model = Contest
        fields = [
            'Contest_Name',
            'Contest_State',
            'is_internal',
            'allow_direct_entry',
            'Contest_Date',
            'start_time',
            'end_time',
            'registration_deadline',
            'freeze_leaderboard_at',
            'max_participants',
            'allowed_languages',
            'Contest_Link',
            'Contest_Poster',
            'Contest_Description',
            'Contest_Rich_Description',
            'rules',
        ]
        labels = {
            'Contest_Name': 'Contest Name',
            'Contest_State': 'Active / Open for Registration',
            'is_internal': 'Built-in Club Coding Contest',
            'allow_direct_entry': 'Allow Direct Contest Entry',
            'max_participants': 'Max Participants',
            'allowed_languages': 'Allowed Languages',
            'Contest_Link': 'External Contest URL',
            'Contest_Poster': 'Poster Image URL',
            'Contest_Description': 'Short Description',
            'Contest_Rich_Description': 'Detailed Overview',
            'rules': 'Contest Rules & Scoring Instructions',
        }
        widgets = {
            'Contest_Name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., April Coding Contest…',
            }),
            'Contest_State': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
            'is_internal': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
            'allow_direct_entry': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
            'max_participants': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'Leave blank for unlimited…',
            }),
            'allowed_languages': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'python,cpp,c,java',
            }),
            'Contest_Link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://www.hackerrank.com/…',
            }),
            'Contest_Poster': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://…',
            }),
            'Contest_Description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Brief summary displayed on the Contests card…',
            }),
            'rules': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Allowed languages, tie-breaker rules, and participation guidelines…',
            }),
        }

    def clean_allowed_languages(self):
        raw = self.cleaned_data.get('allowed_languages') or ''
        codes = [c.strip().lower() for c in raw.split(',') if c.strip()]
        if not codes:
            return 'python,cpp,c,java'
        invalid = [c for c in codes if c not in VALID_LANGUAGE_CODES]
        if invalid:
            allowed_str = ', '.join(sorted(VALID_LANGUAGE_CODES))
            raise ValidationError(f"Unsupported language code(s): {', '.join(invalid)}. Valid options: {allowed_str}.")
        # Preserve order without duplicates
        unique_codes = list(dict.fromkeys(codes))
        return ','.join(unique_codes)

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        contest_date = cleaned_data.get('Contest_Date')
        is_internal = cleaned_data.get('is_internal')
        contest_link = (cleaned_data.get('Contest_Link') or '').strip()

        if not contest_date:
            cleaned_data['Contest_Date'] = start_time or (
                self.instance.Contest_Date if self.instance and self.instance.pk else timezone.now()
            )

        if not is_internal and not contest_link:
            self.add_error(
                'Contest_Link',
                ValidationError("Provide an external contest URL when Built-in Club Coding Contest is disabled.")
            )

        return cleaned_data
