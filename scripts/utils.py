# Helper functions for Profile Crate creation
import json
from rocratepcc import UsedType

from rocrate_validator import services, models

####################
# helper functions #
####################


def load_types_from_context_file(context_file: str) -> list[UsedType]:
    with open(context_file, "r") as f:
        c = json.load(f)
        context = c.get("@context", None)
        if not context:
            raise ValueError('no "@context" found in input file')
        return [UsedType(iri=iri, name=key) for key, iri in context.items()]


#####################
#  crate validation #
#####################
def validate_crate(crate_uri):
    # Create an instance of `ValidationSettings` class to configure the validation
    settings = services.ValidationSettings(
        # Set the path to the RO-Crate root directory
        rocrate_uri=crate_uri,
        # Set the requirement level for the validation
        requirement_severity=models.Severity.REQUIRED,
        # requirement_severity=models.Severity.RECOMMENDED, # use for best practices!
    )

    # Call the validation service with the settings
    result = services.validate(settings)

    # Check if the validation was successful
    if not result.has_issues():
        print("RO-Crate is valid!")
    else:
        print("RO-Crate is invalid!")
        # Explore the issues
        for issue in result.get_issues():
            # Every issue object has a reference to the check that failed, the severity of the issue, and a message describing the issue.
            print(
                f'Detected issue of severity {issue.severity.name} with check "{issue.check.identifier}": {issue.message}'
            )
