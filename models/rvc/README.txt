LingStationX voice models (RVC) - Edit > Voice Skin (RVC)...

Put a voice here as
    Name.pth   (+ Name.index, or any .index whose file name contains Name)
or as a folder per voice
    Name/  holding the .pth and its .index ("added_..." is used before "trained_...").
The voices in the RVC install's weights/ folder (with their logs/<Name>/*.index) are listed too.

The conversion runs in an RVC WebUI install (Settings: the RVC folder, default RVC/ next to the program) with its own Python,
hubert_base.pt and - for the best pitch tracking of singing - rmvpe.pt in that folder.
