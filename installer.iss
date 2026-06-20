[Setup]
AppId={{7A0A6F34-9E33-4E91-A0F5-C05216666D8D}
AppName=WhisperX Indonesia
AppVersion=1.0.0
AppPublisher=WhisperX Indonesia
AppPublisherURL=https://github.com/
DefaultDirName={localappdata}\Programs\WhisperX Indonesia
DefaultGroupName=WhisperX Indonesia
AllowNoIcons=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=installer-output
OutputBaseFilename=WhisperXIndonesia-Setup
UninstallDisplayIcon={app}\WhisperXIndonesia.exe

[Languages]
Name: "indonesian"; MessagesFile: "Indonesian.isl"

[Tasks]
Name: "desktopicon"; Description: "Buat shortcut di Desktop"; GroupDescription: "Shortcut tambahan:"; Flags: unchecked

[Files]
Source: "dist\WhisperXIndonesia\WhisperXIndonesia.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "dist\WhisperXIndonesia\config.json"; DestDir: "{app}"; Flags: ignoreversion onlyifdoesntexist skipifsourcedoesntexist
Source: "dist\WhisperXIndonesia\_internal\*"; DestDir: "{app}\_internal"; Flags: ignoreversion recursesubdirs createallsubdirs

[Dirs]
; Pre-create runtime output directory so the app can write results immediately.
Name: "{app}\output"

[UninstallDelete]
; Remove the output folder on uninstall only when it is empty.
Type: dirifempty; Name: "{app}\output"

[Icons]
Name: "{group}\WhisperX Indonesia"; Filename: "{app}\WhisperXIndonesia.exe"
Name: "{group}\Uninstall WhisperX Indonesia"; Filename: "{uninstallexe}"
Name: "{autodesktop}\WhisperX Indonesia"; Filename: "{app}\WhisperXIndonesia.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\WhisperXIndonesia.exe"; Description: "Jalankan WhisperX Indonesia"; Flags: nowait postinstall skipifsilent
