import eml_parser
import datetime
import json


# read eml file

with open("email.eml", "rb") as f:
    raw_email = f.read()

    # parse eml file
    ep = eml_parser.EmlParser()
    parsed_eml = ep.decode_email_bytes(raw_email)

    # extract email headers
    # print(parsed_eml["header"])

    # extract IOCs
    iocs = {
        "from": parsed_eml["header"].get("from"),
        "authentication_results": parsed_eml["header"]
        .get("header")
        .get("authentication-results"),
    }

    # extract date and time
    parsed_date = parsed_eml["header"].get("date")

    if parsed_date:
        try:
            iocs["date"] = parsed_date.isoformat()
        except ValueError:
            iocs["date"] = parsed_date

print(json.dumps(iocs, indent=4))
