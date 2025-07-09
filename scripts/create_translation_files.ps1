xgettext $(git ls-files '*.py') 
if(!($?))
{
    Write-Host "Error in xgettext"
    exit
}
cp messages.po files/locale/en_US/LC_MESSAGES/ 
if(!($?))
{
    Write-Host "Error in copy file en_US"
    exit
}
cp messages.po files/locale/it_IT/LC_MESSAGES/
if(!($?))
{
    Write-Host "Error in copy file it_IT"
    exit
}
rm messages.po 
if(!($?))
{
    Write-Host "Error removing messages.po"
    exit
}
msgfmt files/locale/en_US/LC_MESSAGES/messages.po -o files/locale/en_US/LC_MESSAGES/main.mo 
if(!($?))
{
    Write-Host "Error generating en_US .mo file"
    exit
}
msgfmt files/locale/it_IT/LC_MESSAGES/messages.po -o files/locale/it_IT/LC_MESSAGES/main.mo
if(!($?))
{
    Write-Host "Error generating it_IT .mo file"
    exit
}