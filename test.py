import itertools
import random

package = {
    "name": "hdf5",
    "versions": ["1.14", "1.12", "1.10"],
    "variants": {
        "mpi": ["on", "off"],
        "fortran": ["on", "off"],
        "cxx": ["on", "off"]
    }
}


def generate_all_configs(pkg):
    """Generate every possible configuration"""
    versions = pkg["versions"]

    variant_names = list(pkg["variants"].keys())
    variant_values = list(pkg["variants"].values())

    configs = []

    for combo in itertools.product(versions, *variant_values):
        version = combo[0]
        variants = dict(zip(variant_names, combo[1:]))

        configs.append({
            "version": version,
            "variants": variants
        })

    return configs


def generate_test_configs(pkg, limit=5):
    """
    Select a small set of interesting configurations
    instead of testing everything.
    """

    all_configs = generate_all_configs(pkg)

    test_configs = []

    # newest version
    newest = pkg["versions"][0]
    oldest = pkg["versions"][-1]

    test_configs.append({
        "version": newest,
        "variants": {"mpi": "on", "fortran": "on", "cxx": "on"}
    })

    test_configs.append({
        "version": newest,
        "variants": {"mpi": "off", "fortran": "off", "cxx": "off"}
    })

    test_configs.append({
        "version": oldest,
        "variants": {"mpi": "on", "fortran": "off", "cxx": "on"}
    })

    test_configs.append({
        "version": oldest,
        "variants": {"mpi": "off", "fortran": "on", "cxx": "off"}
    })

    # add a random configuration
    test_configs.append(random.choice(all_configs))

    return test_configs


if __name__ == "__main__":

    all_configs = generate_all_configs(package)

    print("Total possible configurations:", len(all_configs))
    print()

    print("Selected test configurations:")
    print()

    tests = generate_test_configs(package)

    for t in tests:
        print(t)