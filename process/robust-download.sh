#!/bin/bash
#
# Robuust downloadscript om gegevens van oa. PDOK te downloaden
# Gebaseerd op NLExtract / brk/etl/download-brk.sh
#
# Auteur: Just van den Broecke, Frank Steggink
#
# Probeert o.a. gezipte GML-bestanden van PDOK te downloaden. Er kan nogal wat mis gaan,
# en gebeurt veel in praktijk, vandaar veel checks en retries:
# - connectie wordt vaak verbroken
# - download lijkt ok, maar .zip is 0 bytes
#
# NB soms is .zip file 0 bytes, lijkt vreemd probleem PDOK
# Ligt misschien aan self-signed certificate?
# "WARNING: cannot verify geodatastore.pdok.nl's certificate, issued by `/C=NL/O=QuoVadis Trustlink BV/OU=Issuing Certification Authority/CN=QuoVadis CSP - PKI Overheid CA - G2':
#    Self-signed certificate encountered."
#
# Aanroep: ./robust-download.sh <url> <bestand>

# Download
SOURCE_URL=$1
TARGET_FILE=$2
TARGET_FILE_NAME=$(basename ${TARGET_FILE})

COOKIE="$3"

# Log and exit
function do_exit() {
  local msg=$1
  echo "ERROR: $(date +"%y-%m-%d %H:%M:%S") - ${msg} - exit..."
  exit 1
}

[[ -z ${TARGET_FILE} ]] && do_exit "Onvoldoende argumenten opgegeven!\nAanroep: $0 <url> <bestand>"
[[ -d ${TARGET_FILE} ]] && do_exit "Doelbestand is een directory!"

# WGET="wget -O ${TARGET_FILE} --quiet --no-check-certificate"
CURL="curl -o ${TARGET_FILE} --silent --insecure --location"

# Blijf proberen bestand op te halen tot gelukt
MAX_TRIES=10
TRIES=0
while true
do
  TRIES=$(( TRIES + 1 ))
  [[ ${TRIES} -gt ${MAX_TRIES} ]] && do_exit "Cannot download ${TARGET_FILE_NAME} after ${MAX_TRIES} tries!"

  echo "Robust Downloading ${TARGET_FILE_NAME} ..."
  /bin/rm -f ${TARGET_FILE} > /dev/null 2>&1

  # Haal file op
  echo "cmd=${CURL} ${SOURCE_URL}"
  ${CURL} ${SOURCE_URL}

  # Check download outcome and stop on error
  [[ $? -ne 0 ]] && echo "Download ${TARGET_FILE_NAME} NOT OK - download interrupted, retrying..." && sleep 4 && continue

  # Many times a downloaded seems to succeed but file is 0 bytes, if not break inner loop
  [[ ! -s "${TARGET_FILE}" ]] && echo "Download ${TARGET_FILE_NAME} NOT OK, zero file, retrying...!" &&  continue

  # Download ok: proceed
  # check zipfile content
  if [[ ${TARGET_FILE_NAME} == *.zip ]] || [[ ${TARGET_FILE_NAME} == *.ZIP ]]
  then
    unzip -l ${TARGET_FILE}
    [[ $? -ne 0 ]] && echo "Download ${TARGET_FILE_NAME} NOT OK, zipfile corrupt, retrying..." && continue
  fi

  # ASSERT: we get here when all checks ok
  echo "Download of ${TARGET_FILE_NAME} OK!"
  break
done
