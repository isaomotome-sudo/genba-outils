Unicode true
SetCompressor /SOLID lzma
SetCompressorDictSize 64
RequestExecutionLevel user
Name "REPÈRE"
OutFile "REPERE-1.13-installation-windows.exe"
InstallDir "$LOCALAPPDATA\Programs\REPERE"
BrandingText "REPÈRE 1.13"
ManifestDPIAware true
ManifestSupportedOS all
; WinShell.dll : nsis-resources 3.4.1 (electron-builder-binaries), plugins/x86-unicode
!addplugindir "plugins"
!include MUI2.nsh
!include x64.nsh
!include WinVer.nsh
!define MUI_ICON "icon.ico"
!define MUI_UNICON "icon.ico"
!define CLE "Software\Microsoft\Windows\CurrentVersion\Uninstall\REPERE"
!define AUMID "fr.genba.repere"
!define MUI_FINISHPAGE_TITLE "REPÈRE est installé"
!define MUI_FINISHPAGE_TEXT "Il se trouve dans le menu Démarrer et sur le Bureau.$\r$\n$\r$\nPour l'épingler à la barre des tâches : ouvrez REPÈRE, clic droit sur son icône, puis « Épingler à la barre des tâches »."
!define MUI_FINISHPAGE_RUN "$INSTDIR\REPERE.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Ouvrir REPÈRE"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "French"
VIProductVersion "1.13.0.0"
VIAddVersionKey /LANG=1036 "ProductName" "REPÈRE"
VIAddVersionKey /LANG=1036 "FileDescription" "Installation de REPÈRE"
VIAddVersionKey /LANG=1036 "FileVersion" "1.13.0"
VIAddVersionKey /LANG=1036 "ProductVersion" "1.13.0"
VIAddVersionKey /LANG=1036 "LegalCopyright" "Antoine V. Böhm"

!macro FERMER un
Function ${un}Fermer
  essai:
  IfFileExists "$INSTDIR\REPERE.exe" 0 libre
  ClearErrors
  FileOpen $0 "$INSTDIR\REPERE.exe" a
  IfErrors pris
  FileClose $0
  Goto libre
  pris:
  MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "REPÈRE est ouvert. Enregistrez votre projet, fermez REPÈRE, puis cliquez sur Réessayer." /SD IDCANCEL IDRETRY essai
  Abort
  libre:
  ClearErrors
FunctionEnd
!macroend
!insertmacro FERMER ""
!insertmacro FERMER "un."

Function .onInit
  ${IfNot} ${RunningX64}
  ${OrIfNot} ${AtLeastWin10}
    MessageBox MB_ICONSTOP "REPÈRE demande Windows 10 ou 11, en 64 bits." /SD IDOK
    Abort
  ${EndIf}
FunctionEnd

Section
  SetShellVarContext current
  Call Fermer
  RMDir /r "$INSTDIR"
  ClearErrors
  SetOutPath "$INSTDIR"
  File /r "dist/win-unpacked/*"
  WriteUninstaller "$INSTDIR\Desinstaller REPERE.exe"
  CreateShortcut "$SMPROGRAMS\REPÈRE.lnk" "$INSTDIR\REPERE.exe" "" "$INSTDIR\REPERE.exe" 0 SW_SHOWNORMAL "" "Plan d'installation de chantier"
  CreateShortcut "$DESKTOP\REPÈRE.lnk" "$INSTDIR\REPERE.exe" "" "$INSTDIR\REPERE.exe" 0 SW_SHOWNORMAL "" "Plan d'installation de chantier"
  WinShell::SetLnkAUMI "$SMPROGRAMS\REPÈRE.lnk" "${AUMID}"
  WinShell::SetLnkAUMI "$DESKTOP\REPÈRE.lnk" "${AUMID}"
  WriteRegStr HKCU "${CLE}" "DisplayName" "REPÈRE"
  WriteRegStr HKCU "${CLE}" "DisplayVersion" "1.13.0"
  WriteRegStr HKCU "${CLE}" "Publisher" "Antoine V. Böhm"
  WriteRegStr HKCU "${CLE}" "DisplayIcon" "$INSTDIR\REPERE.exe"
  WriteRegStr HKCU "${CLE}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${CLE}" "UninstallString" '"$INSTDIR\Desinstaller REPERE.exe"'
  WriteRegDWORD HKCU "${CLE}" "EstimatedSize" 362516
  WriteRegDWORD HKCU "${CLE}" "NoModify" 1
  WriteRegDWORD HKCU "${CLE}" "NoRepair" 1
SectionEnd

; Les projets et les réglages de l'utilisateur ne sont jamais touchés.
Section "Uninstall"
  SetShellVarContext current
  Call un.Fermer
  WinShell::UninstShortcut "$SMPROGRAMS\REPÈRE.lnk"
  Delete "$SMPROGRAMS\REPÈRE.lnk"
  Delete "$DESKTOP\REPÈRE.lnk"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "${CLE}"
SectionEnd
