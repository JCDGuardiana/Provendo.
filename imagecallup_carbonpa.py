"""Carbon Physician Access callup GUI (Python 3.9+)."""

import getpass
import hmac
import os
import tkinter as tk
import webbrowser
from datetime import datetime, timezone
from tkinter import messagebox, ttk

HOST = 'https://eaccess.nki.gov.ph'
PATH = '/webviewcarbon/IDM/show.html'
CALLED_AET = 'PLAZA100432'
DISABLE_SEARCH = 'true'

MODES = (
    'PAT', 'ACC', 'STUDY', 'GENERIC',
    'STANDALONEPAT', 'STANDALONEACC', 'STANDALONESTUDY',
)

REQUIRED_FIELDS = {
    'PAT': ('patient',),
    'ACC': ('patient', 'accession'),
    'STUDY': ('uid',),
    'GENERIC': ('uid',),
    'STANDALONEPAT': ('patient',),
    'STANDALONEACC': ('patient', 'accession'),
    'STANDALONESTUDY': ('uid',),
}


def validate_value(label, value):
    if not value.strip() or not value.isascii():
        raise ValueError(f'{label} must be a non-empty ASCII value.')
    if any(char in value for char in '&?#%+ \r\n\t'):
        raise ValueError(f'{label} contains unsupported URL characters.')


def signed_url(mode, user, patient='', accession='', uid='', secret='', now=None):
    if mode not in MODES:
        raise ValueError(f'Unsupported callup mode: {mode}')

    validate_value('Username', user)
    if not secret.strip() or not secret.isascii():
        raise ValueError('An ASCII HMAC secret is required.')

    values = {
        'patient': ('Patient ID', patient),
        'accession': ('Accession number', accession),
        'uid': ('Study or generic UID', uid),
    }
    for field in REQUIRED_FIELDS[mode]:
        label, value = values[field]
        validate_value(label, value)

    timestamp = (now or datetime.now(timezone.utc)).astimezone(
        timezone.utc
    ).strftime('%Y%m%dT%H%M%S.0Z')

    if mode == 'PAT':
        query = f'disableSearch={DISABLE_SEARCH}&loginName={user}&patientID={patient}&timestamp={timestamp}'
    elif mode == 'ACC':
        query = f'accessionNumber={accession}&disableSearch={DISABLE_SEARCH}&loginName={user}&patientID={patient}&timestamp={timestamp}'
    elif mode == 'STUDY':
        query = f'disableSearch={DISABLE_SEARCH}&loginName={user}&studyInstanceUid={uid}&timestamp={timestamp}'
    elif mode == 'GENERIC':
        query = f'disableSearch={DISABLE_SEARCH}&genericContainerUid={uid}&loginName={user}&timestamp={timestamp}'
    elif mode == 'STANDALONEPAT':
        query = f'CalledAet={CALLED_AET}&disableSearch={DISABLE_SEARCH}&loginName={user}&patientID={patient}&timestamp={timestamp}'
    elif mode == 'STANDALONEACC':
        query = f'AccessionNumber={accession}&CalledAet={CALLED_AET}&disableSearch={DISABLE_SEARCH}&loginName={user}&patientID={patient}&timestamp={timestamp}'
    else:
        query = f'CalledAet={CALLED_AET}&disableSearch={DISABLE_SEARCH}&loginName={user}&studyInstanceUid={uid}&timestamp={timestamp}'

    path = f'{PATH}?{query}'
    signature = hmac.new(
        secret.encode('ascii'), path.encode('ascii'), 'sha256'
    ).hexdigest()
    return f'{HOST}{path}&signature={signature}'


def main():
    root = tk.Tk()
    root.title('Carbon Image Callup | Physician Access')
    root.configure(padx=16, pady=12)
    root.columnconfigure(1, weight=1)

    user = tk.StringVar(value=getpass.getuser())
    mode = tk.StringVar(value='STANDALONEPAT')
    patient = tk.StringVar()
    accession = tk.StringVar()
    uid = tk.StringVar()
    secret = tk.StringVar(value=os.getenv('CARBON_HMAC_SECRET', ''))

    ttk.Label(root, text='AD username').grid(row=0, column=0, sticky='w', padx=(0, 10), pady=4)
    ttk.Entry(root, textvariable=user, width=36).grid(row=0, column=1, sticky='ew', pady=4)
    ttk.Label(root, text='Callup mode').grid(row=1, column=0, sticky='w', padx=(0, 10), pady=4)
    ttk.Combobox(root, textvariable=mode, values=MODES, state='readonly', width=34).grid(
        row=1, column=1, sticky='ew', pady=4
    )

    field_widgets = {}
    for row, field, label, variable in (
        (2, 'patient', 'Patient ID / MRN', patient),
        (3, 'accession', 'Accession number', accession),
        (4, 'uid', 'Study Instance UID', uid),
    ):
        field_label = ttk.Label(root, text=label)
        field_label.grid(row=row, column=0, sticky='w', padx=(0, 10), pady=4)
        entry = ttk.Entry(root, textvariable=variable, width=36)
        entry.grid(row=row, column=1, sticky='ew', pady=4)
        field_widgets[field] = (field_label, entry)

    ttk.Label(root, text='HMAC secret').grid(row=5, column=0, sticky='w', padx=(0, 10), pady=4)
    ttk.Entry(root, textvariable=secret, width=36, show='*').grid(row=5, column=1, sticky='ew', pady=4)

    def update_fields(*_):
        required = REQUIRED_FIELDS[mode.get()]
        for field, (field_label, entry) in field_widgets.items():
            if field in required:
                field_label.grid()
                entry.grid()
            else:
                field_label.grid_remove()
                entry.grid_remove()
        field_widgets['uid'][0].configure(
            text='Generic Container UID' if mode.get() == 'GENERIC' else 'Study Instance UID'
        )

    def open_viewer():
        try:
            url = signed_url(
                mode.get(), user.get(), patient.get(),
                accession.get(), uid.get(), secret.get()
            )
            if not webbrowser.open(url):
                raise RuntimeError('No browser could be opened.')
        except (ValueError, OSError, RuntimeError) as exc:
            messagebox.showerror('Callup failed', str(exc), parent=root)

    mode.trace_add('write', update_fields)
    update_fields()
    ttk.Button(root, text='Open Viewer', command=open_viewer).grid(
        row=6, column=0, columnspan=2, pady=10
    )
    root.mainloop()


if __name__ == '__main__':
    main()
