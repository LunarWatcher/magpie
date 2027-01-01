from conan import ConanFile
import os
from conan.tools.files import copy
from pathlib import Path
import shutil

class Magpie(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeToolchain", "CMakeDeps"

    def requirements(self):
        self.requires(
            "openssl/4.1.1",
            # libcurl supports OSSL 4, libcpr doesn't care what libcurl
            # supports, but conan's recipe is still >=3 <4
            force = True
        )
        self.requires("zlib/1.4")

        self.test_requires("cpr/1.15.1",)
        self.test_requires("libcurl/8.24.0")

    def configure(self):
        # Conan's version of libcurl default-disables like all the protocols,
        # including http2. For obvious reasons, this is a tiny bit of a problem
        # when trying to use a libcurl-extension to test an HTTP/2 server
        self.options["libcurl"].with_nghttp2 = True
