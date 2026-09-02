import io
import re
from glob import glob
from os.path import basename, dirname, join, splitext

from setuptools import find_packages, setup

INSTALL_REQUIRES = [
    "inflection==0.5.1",
    "python-dateutil==2.9.0.post0",
    "python-magic==0.4.27",
]
EXTRAS_REQUIRE = {
    "amazon": ["boto3==1.43.83", "boto3-stubs[s3]==1.43.83"],
    "digitalocean": ["boto3==1.43.83", "boto3-stubs[s3]==1.43.83"],
    "google": ["google-cloud-storage==3.13.1", "requests==2.34.2"],
    "local": [
        "filelock==3.32.4",
        "itsdangerous==2.2.0",
        "xattr==1.3.0; sys_platform != 'win32'",
    ],
    "microsoft": ["azure==5.0.0"],
    "minio": ["minio==7.2.20"],
    "rackspace": ["openstacksdk==4.19.1", "rackspacesdk==0.7.5", "requests==2.34.2"],
    "tests": ["flake8==7.3.0", "prettyconf==3.0.1", "pytest==9.1.1", "requests==2.34.2"],
    "lint": [
        "black==26.5.1",
        "flake8-bugbear==25.11.29",
        "flake8==7.3.0",
        "pre-commit==4.6.2",
    ],
    "check": [
        "check-manifest==0.51",
        "docutils==0.23",
        "pygments==2.21.0",
        "readme-renderer==46.0",
        "twine==7.0.0",
    ],
    "docs": [
        "pygments==2.21.0",
        "sphinx==9.1.0",
        "sphinx_autodoc_typehints==3.13.4",
        "sphinx_rtd_theme==3.1.0",
    ],
}
EXTRAS_REQUIRE["dev"] = EXTRAS_REQUIRE["tests"] + EXTRAS_REQUIRE["lint"] + ["tox==4.61.1"]


def read(*names, **kwargs):
    with io.open(
        join(dirname(__file__), *names), encoding=kwargs.get("encoding", "utf8")
    ) as fh:
        return fh.read()


def find_version(fname):
    """Attempts to find the version number in the file names fname.
    Raises RuntimeError if not found.
    """
    version = ""
    with open(fname, "r") as fp:
        reg = re.compile(r'__version__ = [\'"]([^\'"]*)[\'"]')
        for line in fp:
            m = reg.match(line)
            if m:
                version = m.group(1)
                break
    if not version:
        raise RuntimeError("Cannot find version information")
    return version


setup(
    name="cloudstorage",
    version=find_version("src/cloudstorage/__init__.py"),
    license="MIT",
    description="Unified cloud storage API for storage services.",
    long_description="%s\n%s"
    % (
        re.compile("^.. start-badges.*^.. end-badges", re.M | re.S).sub(
            "", read("README.rst")
        ),
        re.sub(":[a-z]+:`~?(.*?)`", r"``\1``", read("CHANGELOG.rst")),
    ),
    long_description_content_type="text/x-rst",
    author="Scott Werner",
    author_email="scott.werner.vt@gmail.com",
    url="https://github.com/ltgc/cloudstorage/",
    packages=find_packages("src", exclude=("test*", "docs*")),
    package_dir={"": "src"},
    py_modules=[splitext(basename(path))[0] for path in glob("src/*.py")],
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.8,<=3.14.7",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Environment :: Web Environment",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.14",
        "Topic :: Internet",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords=" ".join(
        [
            "storage",
            "amazon",
            "aws",
            "s3",
            "azure",
            "rackspace",
            "cloudfiles",
            "google",
            "cloudstorage",
            "gcs",
            "minio",
        ]
    ),
    install_requires=INSTALL_REQUIRES,
    extras_require=EXTRAS_REQUIRE,
    test_suite="tests",
    project_urls={
        "Changelog": "https://cloudstorage.readthedocs.io/en/latest/changelog.html",
        "Issues": "https://github.com/scottwernervt/cloudstorage/issues",
    },
)
