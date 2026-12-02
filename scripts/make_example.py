# This script demonstrates the creation of a skeleton example RO-Crate which declares conformance to the template profile.
# You can freely edit or delete this file.

from rocrate.model import ContextEntity
from rocrate.rocrate import ROCrate

from utils import validate_crate, make_crate_preview


def main():
    crate = ROCrate()
    output_dir = "example/"

    crate.name = f"Example crate for RO-Crate Profile Template"
    crate.description = f"Example crate for RO-Crate Profile Template"
    license = crate.add(
        ContextEntity(
            crate,
            "https://spdx.org/licenses/CC0-1.0",
            properties={
                "@type": "CreativeWork",
                "name": "Creative Commons Zero v1.0 Universal",
                "url": "https://creativecommons.org/publicdomain/zero/1.0/legalcode",
            },
        )
    )
    crate.license = license

    #######################
    # add profile context #
    #######################
    profile_context = (
        "https://esciencelab.org.uk/ro-crate-profile-template/0.1/context.json"
    )
    crate.metadata.extra_contexts.append(profile_context)

    profile_uri = "https://esciencelab.org.uk/ro-crate-profile-template/0.1/profile"
    profile = crate.add(
        ContextEntity(
            crate,
            profile_uri,
            properties={
                "@type": ["CreativeWork", "Profile"],
                "name": "RO-Crate Profile Template",
                "version": "0.1",
            },
        )
    )
    crate.root_dataset.append_to("conformsTo", profile)

    #################
    # write & check #
    #################

    # Writing the RO-Crate metadata:
    crate.write(output_dir)

    validate_crate(output_dir)

    make_crate_preview(output_dir)


if __name__ == "__main__":
    main()
