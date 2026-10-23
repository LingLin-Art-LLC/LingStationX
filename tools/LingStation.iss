; LingStation installer (Inno Setup 6). Built by tools\make_installer.ps1, which stages the folder this script packs:
;   ISCC /DStage=<folder> /DVersion=<x.y.z> /DOut=<folder> tools\LingStation.iss
; Everything runs from the install folder (the program keeps its settings, projects and caches next to the exe), so the folder is made
; writable for ordinary users. Models are components: the default AI model and the speech model are ticked, bigger ones are optional.

#ifndef Stage
  #error pass /DStage=<staged folder>
#endif
#ifndef Version
  #define Version "2030.1.0"
#endif
#ifndef Out
  #define Out "."
#endif

[Setup]
AppId={{B7C1F7C0-5E1B-4C57-9D60-4C1A6E2B6A11}
AppName=LingStation
AppVersion={#Version}
AppPublisher=Ling Lin
AppPublisherURL=https://ling-lang.org
AppSupportURL=https://ling-lang.org
; a per-user folder: no admin rights needed, and the program can save projects, settings and renders right in it
DefaultDirName={localappdata}\Programs\LingStation
DisableDirPage=no
DefaultGroupName=LingStation
DisableProgramGroupPage=yes
OutputDir={#Out}
OutputBaseFilename=LingStation-Setup-{#Version}
#ifdef Icon
SetupIconFile={#Icon}
#endif
UninstallDisplayIcon={app}\LingStation.exe
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
; the models are already compressed (quantised weights): a solid LZMA stream would cost minutes and gain nothing
Compression=lzma2/fast
SolidCompression=no
DiskSpanning=yes
DiskSliceSize=2000000000
WizardStyle=modern
LicenseFile={#Stage}\LICENSE.txt

[Types]
Name: "full"; Description: "Full installation (recommended)"
Name: "compact"; Description: "Compact installation (no AI or speech models)"
Name: "custom"; Description: "Custom installation"; Flags: iscustom

[Components]
Name: "main"; Description: "LingStation"; Types: full compact custom; Flags: fixed
Name: "ai"; Description: "Qwen3 1.7B (the default AI helper for instrument choice, lyrics and mixing)"; Types: full; ExtraDiskSpaceRequired: 0
Name: "ai_small"; Description: "Qwen3 0.6B (smaller and faster, lower quality)"; Types: custom
Name: "ai_large"; Description: "Qwen3 4B (best quality, needs a strong computer)"; Types: custom
Name: "stt"; Description: "Whisper small (speech to text for lyrics and subtitles, runs on this computer)"; Types: full

[Dirs]
; the program writes its settings, projects, caches and recordings beside the exe
Name: "{app}"; Permissions: users-modify
Name: "{app}\projects"; Permissions: users-modify
Name: "{app}\cache"; Permissions: users-modify
Name: "{app}\renders"; Permissions: users-modify

[Files]
Source: "{#Stage}\LingStation.exe"; DestDir: "{app}"; Components: main; Flags: ignoreversion
Source: "{#Stage}\Ling.toml"; DestDir: "{app}"; Components: main; Flags: ignoreversion
Source: "{#Stage}\README.md"; DestDir: "{app}"; Components: main; Flags: ignoreversion
Source: "{#Stage}\LICENSE.txt"; DestDir: "{app}"; Components: main; Flags: ignoreversion
Source: "{#Stage}\ling\*"; DestDir: "{app}\ling"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Stage}\scripts\*"; DestDir: "{app}\scripts"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs skipifsourcedoesntexist
Source: "{#Stage}\instruments\*"; DestDir: "{app}\instruments"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Stage}\library\*"; DestDir: "{app}\library"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs skipifsourcedoesntexist
Source: "{#Stage}\assets\font.ttf"; DestDir: "{app}\assets"; Components: main; Flags: ignoreversion
Source: "{#Stage}\assets\icon.png"; DestDir: "{app}\assets"; Components: main; Flags: ignoreversion
Source: "{#Stage}\assets\startup.wav"; DestDir: "{app}\assets"; Components: main; Flags: ignoreversion
Source: "{#Stage}\assets\fonts\*"; DestDir: "{app}\assets\fonts"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Stage}\assets\soundfonts\*"; DestDir: "{app}\assets\soundfonts"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Stage}\assets\templates\*"; DestDir: "{app}\assets\templates"; Components: main; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#Stage}\assets\models\tokenizer.json"; DestDir: "{app}\assets\models"; Components: ai ai_small ai_large; Flags: ignoreversion
Source: "{#Stage}\assets\models\Qwen3-1.7B-Q8_0.gguf"; DestDir: "{app}\assets\models"; Components: ai; Flags: ignoreversion nocompression
Source: "{#Stage}\assets\models\Qwen3-0.6B-Q8_0.gguf"; DestDir: "{app}\assets\models"; Components: ai_small; Flags: ignoreversion nocompression
Source: "{#Stage}\assets\models\Qwen3-4B-Q4_K_M.gguf"; DestDir: "{app}\assets\models"; Components: ai_large; Flags: ignoreversion nocompression
Source: "{#Stage}\models\whisper\small\*"; DestDir: "{app}\models\whisper\small"; Components: stt; Flags: ignoreversion nocompression

[Icons]
Name: "{group}\LingStation"; Filename: "{app}\LingStation.exe"; WorkingDir: "{app}"
Name: "{group}\LingStation projects"; Filename: "{app}\projects"
Name: "{group}\Uninstall LingStation"; Filename: "{uninstallexe}"
Name: "{autodesktop}\LingStation projects"; Filename: "{app}\projects"; Tasks: projecticon
Name: "{autodesktop}\LingStation"; Filename: "{app}\LingStation.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Tasks]
Name: "projecticon"; Description: "Create a desktop shortcut to the projects folder"; GroupDescription: "Shortcuts:"
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"

[Run]
Filename: "{app}\LingStation.exe"; Description: "Launch LingStation"; WorkingDir: "{app}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
; what the program created at run time (projects are kept: they are the user's music)
Type: filesandordirs; Name: "{app}\cache"
Type: files; Name: "{app}\settings.txt"
Type: files; Name: "{app}\lingstation.log"
Type: files; Name: "{app}\lingstation_crash.log"
Type: files; Name: "{app}\autosave_untitled.json"
