# Builds the histUtils extension. Run it through the Makefile (make),
# or by hand from this directory: python3 setup.py build_ext --inplace
import subprocess

from setuptools import setup, Extension
from Cython.Build import cythonize


def root_config(option):
    return subprocess.check_output(['root-config', option], text=True).split()


extensions = [Extension('histUtils',
                        ['histUtils.pyx'],
                        language='c++',
                        extra_compile_args=root_config('--cflags'),
                        extra_link_args=root_config('--libs'),
                        )]

setup(
  name='histUtils',
  ext_modules=cythonize(extensions)
)
