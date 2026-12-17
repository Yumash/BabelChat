; BabelChat Windows installer (per-user, no UAC).
; Staging layout expected under StagingDir:
;   BabelChat.exe
;   addon\BabelChat\...  (full addon tree)
;
; Build (from repo root after staging):
;   iscc /DMyAppVersion=3.5.0-alpha.1 /DStagingDir=%CD%\dist\installer /DOutputDir=%CD%\dist packaging\windows\BabelChat.iss

#ifndef MyAppVersion
  #define MyAppVersion "0.0.0-dev"
#endif
#ifndef StagingDir
  #define StagingDir "..\..\dist\installer"
#endif
#ifndef OutputDir
  #define OutputDir "..\..\dist"
#endif

#define MyAppName "BabelChat"
#define MyAppPublisher "Andrey Yumashev"
#define MyAppURL "https://github.com/Yumash/BabelChat"
#define MyAppExeName "BabelChat.exe"

[Setup]
AppId={{A8F3C2E1-9B74-4D6A-8E21-5C0F1A7B3D90}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
DefaultDirName={localappdata}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir={#OutputDir}
OutputBaseFilename=BabelChat-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#MyAppExeName}
CloseApplications=yes
SetupLogging=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "installretail"; Description: "Install the addon for WoW Retail (_retail_)"; GroupDescription: "World of Warcraft addon"; Flags: checkedonce
Name: "installforever"; Description: "Install the addon for WoW Forever (_forever_)"; GroupDescription: "World of Warcraft addon"; Flags: checkedonce

[Files]
; Companion always installs — no Tasks: clause (NEGATIVE: unchecked addon tasks still leave the app).
Source: "{#StagingDir}\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#StagingDir}\addon\BabelChat\*"; DestDir: "{code:RetailAddOnsDir}\BabelChat"; Flags: ignoreversion recursesubdirs createallsubdirs; Tasks: installretail; Check: RetailAddOnsReady
Source: "{#StagingDir}\addon\BabelChat\*"; DestDir: "{code:ForeverAddOnsDir}\BabelChat"; Flags: ignoreversion recursesubdirs createallsubdirs; Tasks: installforever; Check: ForeverAddOnsReady

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent

[Code]
var
  WowRootPage: TInputDirWizardPage;
  RetailAddOnsPath: String;
  ForeverAddOnsPath: String;

function StripTrailingSlash(const S: String): String;
begin
  Result := S;
  while (Length(Result) > 0) and (Result[Length(Result)] = '\') do
    SetLength(Result, Length(Result) - 1);
end;

function ParentDir(const S: String): String;
var
  I: Integer;
begin
  Result := StripTrailingSlash(S);
  I := Length(Result);
  while (I > 0) and (Result[I] <> '\') do
    Dec(I);
  if I > 1 then
    Result := Copy(Result, 1, I - 1)
  else
    Result := '';
end;

function DetectWowInstallPath: String;
var
  P: String;
begin
  Result := '';
  if RegQueryStringValue(
       HKLM32,
       'SOFTWARE\WOW6432Node\Blizzard Entertainment\World of Warcraft',
       'InstallPath',
       P
     ) then
  begin
    P := StripTrailingSlash(P);
    if DirExists(P) then
    begin
      Result := P;
      Exit;
    end;
  end;

  if DirExists('C:\Program Files (x86)\World of Warcraft') then
    Result := 'C:\Program Files (x86)\World of Warcraft'
  else if DirExists('C:\Program Files\World of Warcraft') then
    Result := 'C:\Program Files\World of Warcraft'
  else if DirExists('D:\World of Warcraft') then
    Result := 'D:\World of Warcraft'
  else if DirExists('D:\Games\World of Warcraft') then
    Result := 'D:\Games\World of Warcraft';
end;

function ResolveRetailAddOns(const InstallPath: String): String;
var
  Root: String;
begin
  Result := '';
  Root := StripTrailingSlash(InstallPath);
  if Root = '' then
    Exit;
  if CompareText(ExtractFileName(Root), '_retail_') = 0 then
  begin
    if DirExists(Root + '\Interface\AddOns') or DirExists(Root + '\Interface') then
      Result := Root + '\Interface\AddOns';
    Exit;
  end;
  if DirExists(Root + '\_retail_\Interface\AddOns') or DirExists(Root + '\_retail_\Interface') then
    Result := Root + '\_retail_\Interface\AddOns'
  else if DirExists(Root + '\_retail_') then
    Result := Root + '\_retail_\Interface\AddOns';
end;

function ResolveForeverAddOns(const InstallPath: String): String;
var
  Root, Parent: String;
begin
  Result := '';
  Root := StripTrailingSlash(InstallPath);
  if Root = '' then
    Exit;
  if CompareText(ExtractFileName(Root), '_retail_') = 0 then
  begin
    Parent := ParentDir(Root);
    if (Parent <> '') and (DirExists(Parent + '\_forever_\Interface\AddOns') or DirExists(Parent + '\_forever_')) then
      Result := Parent + '\_forever_\Interface\AddOns';
    Exit;
  end;
  if DirExists(Root + '\_forever_\Interface\AddOns') or DirExists(Root + '\_forever_') then
    Result := Root + '\_forever_\Interface\AddOns';
end;

procedure RefreshAddonPaths;
var
  InstallPath: String;
begin
  InstallPath := '';
  if WowRootPage <> nil then
    InstallPath := StripTrailingSlash(WowRootPage.Values[0]);
  if InstallPath = '' then
    InstallPath := DetectWowInstallPath;

  RetailAddOnsPath := ResolveRetailAddOns(InstallPath);
  ForeverAddOnsPath := ResolveForeverAddOns(InstallPath);

  { Allow an explicit browse that already points at a client root. }
  if (RetailAddOnsPath = '') and DirExists(InstallPath + '\Interface\AddOns') then
  begin
    if Pos('\_forever_', LowerCase(InstallPath)) > 0 then
      ForeverAddOnsPath := InstallPath + '\Interface\AddOns'
    else if Pos('\_retail_', LowerCase(InstallPath)) > 0 then
      RetailAddOnsPath := InstallPath + '\Interface\AddOns';
  end;
end;

function RetailAddOnsDir(Param: String): String;
begin
  Result := RetailAddOnsPath;
end;

function ForeverAddOnsDir(Param: String): String;
begin
  Result := ForeverAddOnsPath;
end;

function RetailAddOnsReady: Boolean;
begin
  RefreshAddonPaths;
  Result := RetailAddOnsPath <> '';
end;

function ForeverAddOnsReady: Boolean;
begin
  RefreshAddonPaths;
  Result := ForeverAddOnsPath <> '';
end;

procedure InitializeWizard;
begin
  WowRootPage := CreateInputDirPage(
    wpSelectTasks,
    'World of Warcraft folder',
    'Used to install the BabelChat addon into Retail and/or Forever.',
    'Pick the World of Warcraft install folder (the one that contains _retail_ and/or _forever_).' + #13#10 +
      'Leave empty to skip addon copy when a client is not found.',
    False,
    ''
  );
  WowRootPage.Add('WoW install folder');
  WowRootPage.Values[0] := DetectWowInstallPath;
  RefreshAddonPaths;
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
  Result := False;
  if (WowRootPage <> nil) and (PageID = WowRootPage.ID) then
  begin
    { Skip browse page when neither addon task is selected. }
    Result := not (WizardIsTaskSelected('installretail') or WizardIsTaskSelected('installforever'));
  end;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (WowRootPage <> nil) and (CurPageID = WowRootPage.ID) then
    RefreshAddonPaths;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssInstall then
    RefreshAddonPaths;
end;
