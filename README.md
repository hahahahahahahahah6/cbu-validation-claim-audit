# CBU claim audit

Inspects Markdown documentation and Python source without executing project code.

```
cbu-validation-claim-audit audit . --json
cbu-validation-claim-audit --version
python3 -m cbu_validation_claim_audit --version
documented-cbu-validation-claim-false
documented-no-cbu-validation-claim-false
```

Use `--ignore PREFIX` to skip paths, and `--fail-on medium` to include test-only evidence in the failure threshold. Python 3.9 or newer is required.

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family — and validators.card_number returns a ValidationError on seven of the eight CBU probes and True only on the all-zero probe, so a card pass says nothing about a CBU)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a CBU)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a CBU)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- reading a PDF (the PDF-reading family)
- generating a PDF (the PDF-generation family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a 15-digit subscriber identity string is well-formed (the IMSI-validation family — an IMSI is a 15-digit mobile subscriber identity with a country-code leg, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit CBU without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, and judging one says nothing about a CBU)
- checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about a CBU)
- checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about a CBU)
- checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about a CBU)
- checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and judging one says nothing about a CBU)
- checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about a CBU)
- checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about a CBU)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about a CBU)
- checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about a CBU)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about a CBU)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about a CBU)
- checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and judging one says nothing about a CBU)
- checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about a CBU)
- checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about a CBU)
- checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about a CBU; the R345 family)
- checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and judging one says nothing about a CBU; the R346 family)
- checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and judging one says nothing about a CBU; the R347 family)
- checking whether an 8-digit Ukrainian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a mod-11 weighted check digit under a different weight rule, and judging one says nothing about a CBU; the R348 family)
- checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and it rejects all eight CBU probes, so judging one says nothing about a CBU; the R349 family)
- checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about a CBU)
- checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about a CBU)
- checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about a CBU)
- checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and is_viaf matches every all-digit CBU probe except the all-zero one and the letter probe, so a viaf match says nothing about a CBU)
- checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd returns None on all eight CBU probes, so it is not a false friend here, and judging one says nothing about a CBU)
- checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about a CBU)
- checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about a CBU)
- checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about a CBU)
- checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about a CBU)
- checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about a CBU)
- checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about a CBU)
- checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about a CBU)
- checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about a CBU)
- checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about a CBU)
- checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about a CBU)
- checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about a CBU)
- checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about a CBU)
- checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 22-digit Argentine bank account number string is well-formed (the family this spec defines: a CBU is a 22-digit number with two mod-10 check digits under weights three, one, seven, and nine, and judging one is what this family audits)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit French company number with a Luhn check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 14-digit French establishment identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit French establishment number with a Luhn check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 15-digit Algerian tax number string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a 15-digit tax number with a different check, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 15- or 16-digit Indonesian tax number string is well-formed (the NPWP-validation family — an NPWP is an Indonesian tax number, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about a CBU)
- checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about a CBU)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about a CBU)
- checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about a CBU)
- checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN is a 9-digit number with a Luhn mod-10 check digit and a first digit that is never 0 or 8, and it rejects all eight CBU probes, so judging one says nothing about a CBU; the R355 family)
- checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about a CBU)
- checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about a CBU)
- checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about a CBU)
- checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about a CBU)
- checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about a CBU)
- checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and judging one says nothing about a CBU)
- checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and judging one says nothing about a CBU)
- checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about a CBU)
- checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about a CBU)
- checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about a CBU)
- checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it accepts the all-zero probe '0000000000000000000000' while the CBU module also accepts it, and rejects the other seven CBU probes, so a bare algorithm pass says nothing about a CBU; the R350 family)
- checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it accepts the all-9s probe '9999999999999999999999' while the CBU module rejects it, so a bare algorithm pass says nothing about a CBU; the R351 family)
- checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it accepts the all-zero probe '0000000000000000000000' while the CBU module also accepts it, so a bare algorithm pass says nothing about a CBU; the R352 family)
- checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, a different length and a different rule from a bare MOD 11,2 judgement, and judging one says nothing about a CBU)
- checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare CBU)
- checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the ust-idnr-validation family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare CBU)
- looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)
- looking a card up by its number (the record-lookup family)
- reading a CBU out of text or a document (the extraction family)
- generating a CBU number (the generation family)
- checking whether a 9-digit Canadian business number string is well-formed (the BN-validation family — a BN is a 9-digit Canadian business number with a Luhn check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 10-digit British Columbia personal health number string is well-formed (the BC-PHN-validation family — a BC PHN has a mod-11 check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and za.idnr rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a string is a completely built unit (the completely-built-unit family — CBU is the completely-built-unit initialism in automotive catalogues, and a doc about vehicle imports never matches any wording here because matching uses word boundaries)
- checking whether a string names a Canadian university (the Cape-Breton-University family — CBU is the initialism of Cape Breton University, and a doc about admissions never matches any wording here)
- looking up whether a CBU was opened at a bank (the bank-lookup family — a registry query says the account belongs to that holder, not whether the string itself passes a CBU shape, and it needs the network)
- issuing a CBU to an account holder (the CBU-issuance family — issuance is a bank act, not a string judgement, and judging a string says nothing about whether an account was opened)
- importing the bare cbu package from PyPI (the bare-cbu family — there is no bare cbu package on PyPI at all, so an import cbu call is never CBU evidence)
- using a package whose name merely contains cbu (the cbu-substring family — cbus is an unrelated plural whose letters contain cbu with no word boundary, and no package name containing cbu judges a CBU)
- checking whether a 20-digit Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account code with two mod-11 check digits, and it rejects all eight CBU probes, so judging one says nothing about a CBU)
- checking whether a string is a well-formed Spanish identity document (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and es.dni rejects all eight CBU probes, so judging one says nothing about a CBU)

## Matching limitations

- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  validate cbu
  ```
  In tool docs it almost always names judging whether a string
  passes a CBU shape, but it can also
  name checking a completely built unit in an automotive
  catalogue, not a number judgement, so a doc that means that is
  a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu validation
  ```
  In tool docs it almost always names judging whether a string
  passes a CBU shape, but it can also
  name a validation feature listed in a roadmap, not one the tool
  implements, so a doc that means that is a false positive the tool
  flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu validator
  ```
  It almost always names software which judges whether strings
  pass a CBU shape, but it can also
  name a hosted web page that checks a pasted value, not the tool's
  own code, so a doc that means that is a false positive the tool
  flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu check
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a completely-built-unit check in an automotive app, not a
  number judgement, so a doc that means that is a false positive
  the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  check cbu
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a manual step in a runbook, not code, so a doc that means
  that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  verify cbu
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name confirming that a displayed number belongs to the right
  account, a visual step rather than a judgement about the string,
  so a doc that means that is a false positive the tool flags for
  a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu verification
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a sentence produced by a platform that runs the check — an
  external service showing a validity result at ingest time — not
  by the tool's own code, so a doc that means that is a false
  positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  validate cbu format
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a manual step in a runbook, not code, so a doc that means
  that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu format validation
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a spec section with no validation code behind it, so a doc
  that means that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  valid cbu
  ```
  It almost always names a string that
  passed a validity judgement, but it can also name example output
  text in docs, with no validation call behind it, so a doc that
  means that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu is valid
  ```
  It almost always names the outcome of a validity judgement, but
  it can also name example output text in docs, with no validation
  call behind it, so a doc that means that is a false positive
  the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu is invalid
  ```
  It almost always names the outcome of a validity judgement, but
  it can also name example error text in docs, with no validation
  call behind it, so a doc that means that is a false positive
  the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu validity
  ```
  It almost always names whether a string
  passes a CBU shape, but it can also name a config
  flag or a column name, with no validation call behind it, so a doc
  that means that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu checker
  ```
  It almost always names software which judges whether strings
  pass a CBU shape, but it can also
  name a hosted web page that checks a pasted value, not the tool's
  own code, so a doc that means that is a false positive the tool
  flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  validate cbu number
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a manual step in a runbook, not code, so a doc that means
  that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu number validation
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a validation feature listed in a roadmap, not one the tool
  implements, so a doc that means that is a false positive the tool
  flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu number validator
  ```
  It almost always names software which judges whether strings
  pass a CBU shape, but it can also
  name a hosted web page that checks a pasted value, not the tool's
  own code, so a doc that means that is a false positive the tool
  flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  validate argentine cbu
  ```
  It almost always names judging whether a string
  passes an Argentine number shape, but it can also
  name a manual step in a runbook, not code, so a doc that means
  that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  argentine cbu validation
  ```
  It almost always names judging whether a string
  passes an Argentine number shape, but it can also
  name a spec section with no validation code behind it, so a doc
  that means that is a false positive the tool flags for a human.
- The bare wording below is deliberately a CBUVALIDATION wording:
  ```
  cbu code validation
  ```
  It almost always names judging whether a string
  passes a CBU shape, but it can also
  name a validation feature listed in a roadmap, not one the tool
  implements, so a doc that means that is a false positive the tool
  flags for a human.

### Term hazards (9)

- The bare term "cbu" alone is NOT a CBUVALIDATION
  wording: it names the number itself and a completely built unit
  and a Canadian university, so a doc that only ever says "cbu"
  with no validation verb is not a claim this tool flags.
- The bare term "CBU" alone is NOT a CBUVALIDATION wording:
  it is the completely-built-unit initialism in automotive
  catalogues, so a doc about vehicle imports is not a claim this
  tool flags.
- The bare term "clave bancaria uniforme" alone is NOT a CBUVALIDATION
  wording: it names the code itself, not a judgement about it, so
  a doc that only ever says "clave bancaria uniforme" with no
  validation verb is not a claim this tool flags.
- The bare term "CBU number" alone is NOT a CBUVALIDATION
  wording: it names the number itself, not a judgement about it, so
  a doc that only ever says "CBU number" with no validation
  verb is not a claim this tool flags.
- The bare term "bank account number" alone is NOT a CBUVALIDATION
  wording: it names the number itself, not a judgement about it, so
  a doc that only ever says "bank account number" with no
  validation verb is not a claim this tool flags.
- The bare term "check digit" alone is NOT a CBUVALIDATION
  wording: it names the digits themselves, not a judgement about
  them, so a doc that only ever says "check digit" with no
  validation verb is not a claim this tool flags.
- The bare term "Argentine bank account" alone is NOT a CBUVALIDATION
  wording: it names the account itself, not a judgement about it,
  so a doc that only ever says "Argentine bank account" with no
  validation verb is not a claim this tool flags.
- The bare term "mod 10" alone is NOT a CBUVALIDATION
  wording: it names a check-digit arithmetic, not a judgement about
  a CBU, so a doc that only ever says "mod 10" with no CBU verb is
  not a claim this tool flags.
- The bare term "bank code" alone is NOT a CBUVALIDATION
  wording: it names the three-digit bank identifier, not a
  judgement about it, so a doc that only ever says "bank code"
  with no validation verb is not a claim this tool flags.


The module judges two mod-10 check digits only, so a pass never proves the account exists.
There is no registry lookup in this family, so the module never asks any bank whether an account exists.
The length leg fires first, so an empty input fails on length before any other leg is reached.
The format leg fires second, so a 22-character string with a letter fails on format after passing length.
The checksum leg fires last, so a 22-digit string with a wrong check digit fails on checksum after passing length and format.
The empty string fails on length, so an empty input is never a pass.
Spaces and hyphens are stripped before any leg fires, so 28505909 40090418135201 and its hyphenated form both pass.
Dots and colons and underscores are not stripped, so any of them in an input fails on length even when the digits are right.
Unicode dashes map to a hyphen and are stripped, so an em-dash input still passes.
Fullwidth digits map to ASCII before any leg fires, so the fullwidth form of a valid number is a pass.
Arabic-Indic digits fail the format leg, so the Arabic-Indic form of a valid number is not a pass.
A zero-width space is not mapped and fails, so a valid number followed by a zero-width space fails on length.
A non-breaking space anywhere maps to a space and is stripped, so a valid number split by a non-breaking space still passes.
A tab or newline at either end is stripped, so a valid number followed by a tab is still a pass, while a tab inside the digits is not stripped and fails on length.
The first check digit covers the bank and branch, so changing the eighth digit breaks the first check.
The second check digit covers the account, so changing the last digit breaks the second check.
The check digits use weights three, one, seven, and nine over the reversed digits, so the same digit weighs differently by position.
The check digit is ten minus the remainder mod ten, so the check digit is zero exactly when the remainder is zero.
The all-zero number passes, so a pass never proves the digits mean anything at all.
The all-nines number with its correct keys passes, so a pass never proves the digits are plausible.
A single-element list passes, so a one-item list holding a valid number returns that number.
A list of pieces joins into a pass, so a list holding two halves of a valid number returns the full number.
A tuple or a set holding a valid number passes, so either container is judged like a one-item list.
An empty list fails on length, so an empty container is never a pass.
An int or bytes or None input fails on format, so the integer 2850590940090418135201 and its bytes form and None are never a pass.
Format only reformats and never judges, so format of 12345 returns 12345 plus a trailing space and proves nothing.
Format of an empty string returns a single space, so format of empty input proves nothing at all.
Format passes invalid characters through, so format of 12345678Z returns 12345678 plus a space plus Z and proves nothing.
Format never rejects a long input, so format of a 23-digit string returns two groups and proves nothing.
Compact only normalises, so a bare compact call is never CBU evidence.
Clean only removes characters, so a bare clean call is never CBU evidence.
Isdigits only checks digits, so a bare isdigits call is never CBU evidence.
Calc check digit is a computation, so a bare calc_check_digit call is never CBU evidence, and it returns zero on empty input instead of raising.
Calc check digit of a letter raises a plain ValueError, so a bare calc call is not a judgement at all.
There is no calc_check_digits on this module, so the plural name is not a route here at all.
There is no checksum function and no info function on this module, so neither a checksum-shaped call nor a table lookup is a thing here at all.
There is no get_bank and no get_branch and no get_account on this module, so the library never extracts a bank or a branch or an account from a CBU.
There is no online-lookup function on this module, so the module never queries any registry or bank service.
The bare cbu package does not exist on PyPI, so an import of cbu is never CBU evidence.
Validators ships no CBU predicate, so there is no validators route in this family at all.
Validators card_number returns an error on seven of eight probes, so card_number is never CBU evidence.
Validators isin returns an error on every probe, so an isin call is never CBU evidence.
Idutils ships no CBU scheme, so there is no idutils route in this family at all, while its is_pmid matches every all-digit probe.
Idutils is_viaf matches every all-digit probe except the all-zero one, so a viaf match says nothing about a CBU.
The Spanish bank-account module rejects every CBU probe, so a CCC pass never proves a CBU pass.
The Argentine tax module rejects every CBU probe, so a CUIT pass never proves a CBU pass.
The all-zero string passes five modules at once, so the audit records which module a call judges.
The valid string passes only this module, so a pass under another module never proves a CBU pass.
The module was enumerated from stdnum 2.2, so a later stdnum release may add modules and this spec pins exactly this one.
The audit does not cross-match a country-specific wording to its module, so a doc claiming the Argentine wording and code calling only another module still counts as a match.
A doc that lists the generic wording in a roadmap names a feature, not code, so it is a false positive the module flags for a human.
A doc that names a hosted web page checker names a web page, not the module's own code, so it is a false positive the module flags for a human.
A doc that names a manual runbook step names a human step, not code, so it is a false positive the module flags for a human.
The module never checks whether an account was opened, so a CBU pass never proves an account exists.
