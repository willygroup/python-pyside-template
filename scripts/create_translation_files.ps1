xgettext -j -o files/locale/en_US/LC_MESSAGES/messages.po $(git ls-files '*.py') 
if(!($?))
{
    Write-Host "Error in xgettext en_US"
    exit
}
xgettext -j -o files/locale/it_IT/LC_MESSAGES/messages.po $(git ls-files '*.py') 
if(!($?))
{
    Write-Host "Error in xgettext it_IT"
    exit
}
