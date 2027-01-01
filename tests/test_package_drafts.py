#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Synthetic first-party recipe controls; never builds or executes upstream code."""
from contextlib import contextmanager
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import shlex
import signal
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
COMPRESSION = {'bzip2': '1.0.8', 'gzip': '1.15', 'xz': '5.8.5', 'zstd': '1.6.0'}
SOURCE_TOOLS = {'patch': '2.8.1', 'diffutils': '3.12', 'sed': '4.10', 'm4': '1.4.21'}
SOURCE_COMMANDS = {'patch': ['patch'], 'diffutils': ['cmp', 'diff', 'diff3', 'sdiff'],
                   'sed': ['sed'], 'm4': ['m4']}
TEXT_TOOLS = {'grep': '3.12', 'findutils': '4.11.0', 'gawk': '5.4.2', 'less': '692', 'tree': '2.3.2'}
TEXT_OUTPUTS = {'grep': ['src/grep'], 'findutils': ['find/find', 'xargs/xargs'],
                'gawk': ['gawk'], 'less': ['less'], 'tree': ['tree']}
TREE_UNITS = ('color.c file.c filter.c hash.c html.c info.c json.c list.c tree.c unix.c '
              'util.c xml.c strverscmp.c').split()
ARCHIVES = {'tar': '1.35', 'libarchive': '3.8.11', 'libzip': '1.12.1'}
BUILD_TOOLS = {'pkgconf': '3.0.11', 'ninja': '1.13.2', 'autoconf': '2.73',
               'automake': '1.20', 'libtool': '2.6.2'}
GENERATORS = {'flex': '2.7.22', 'bison': '3.8.2', 'gperf': '3.3', 're2c': '4.6'}
DATA_LIBS = {'expat': '2.11.0', 'jsoncpp': '1.9.8', 'libyaml': '0.2.7', 'utf8proc': '2.12.0'}
DATA_HEADERS = {
    'expat': ['lib/expat.h', 'lib/expat_external.h'],
    'jsoncpp': ['include/json/' + stem + '.h' for stem in
                'allocator assertions config forwards json json_features reader value version writer'.split()],
    'libyaml': ['include/yaml.h'],
    'utf8proc': ['utf8proc.h'],
}
DATA_NOTICES = {'expat': 'COPYING', 'jsoncpp': 'LICENSE', 'libyaml': 'License', 'utf8proc': 'LICENSE.md'}
EVENT_HEADERS = {
    'libevent': ['include/' + name + '.h' for name in 'evdns evrpc event evhttp evutil'.split()] +
                ['include/event2/' + name + '.h' for name in (
                    'buffer bufferevent bufferevent_compat bufferevent_struct buffer_compat '
                    'dns dns_compat dns_struct event event_compat event_struct http http_compat '
                    'http_struct keyvalq_struct listener rpc rpc_compat rpc_struct tag tag_compat '
                    'thread util visibility').split()],
    'libuv': ['include/uv.h'] + ['include/uv/' + name + '.h' for name in (
        'aix bsd darwin errno linux os390 posix sunos threadpool tree unix version win').split()],
}
INET_NOTICE = (b'/*\n * Copyright (c) 2004 by Internet Systems Consortium, Inc. ("ISC")\n'
               b' * Permission to use fixture\n */\n')
ENCODING_LIBS = {'libtasn1': '4.21.0', 'libcbor': '0.15.2'}
ENCODING_ARCHIVES = {'libtasn1': 'libtasn1.a', 'libcbor': 'libcbor.a'}
ENCODING_SOURCE = {'libtasn1': ['lib/' + f for f in ['ASN1.c', 'ASN1.y', 'includes/libtasn1.h.in', 'libtasn1.map']] + ['NEWS.md', 'doc/libtasn1.texi']}
ENCODING_CONFIG = {'libtasn1': ['config.h', 'Makefile', 'lib/Makefile', 'lib/gl/Makefile', 'lib/includes/libtasn1.h'],
                   'libcbor': ['CMakeCache.txt', 'build.ninja', 'cbor/configuration.h', 'src/cbor/cbor_export.h']}
CBOR_HEADERS = ['cbor.h'] + ['cbor/' + n + '.h' for n in 'arrays bytestrings callbacks common data encoding floats_ctrls ints maps serialization streaming strings tags'.split()] + ['cbor/internal/' + n + '.h' for n in 'array_utils builder_callbacks encoders loaders map_utils memory_utils stack unicode'.split()]
CBOR_NOTICES = ['LICENSE.md'] + ['LICENSES/' + n + '.txt' for n in 'Apache-2.0 BSD-2-Clause BSD-3-Clause CC0-1.0 MIT'.split()]
CBOR_OFF = 'BUILD_SHARED_LIBS BUILD_TESTING WITH_TESTS WITH_EXAMPLES WITH_BENCHMARKS SANITIZE COVERAGE HUGE_FUZZ PRINT_FUZZ CMAKE_INTERPROCEDURAL_OPTIMIZATION CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELEASE'.split()
ENCODING_SOURCE['libcbor'] = ['CMakeLists.txt', 'CMakeModules/JoinPaths.cmake', 'src/CMakeLists.txt', 'src/cbor/configuration.h.in'] + ['src/' + h for h in CBOR_HEADERS]

# Independent literal oracle from RHash-1.4.7/librhash/Makefile in the held archive.
RHASH_SOURCES = (
    'algorithms.c byte_order.c plug_openssl.c rhash.c rhash_torrent.c aich.c '
    'blake2b.c blake2s.c blake3.c crc32.c crc64.c ed2k.c edonr.c hex.c md4.c md5.c '
    'sha1.c sha_ni.c sha256.c sha512.c sha3.c ripemd-160.c gost12.c gost94.c '
    'has160.c snefru.c tiger.c tiger_sbox.c tth.c torrent.c util.c whirlpool.c '
    'whirlpool_sbox.c').split()
RHASH_HEADERS = (
    'algorithms.h byte_order.h plug_openssl.h rhash.h rhash_torrent.h aich.h '
    'blake2b.h blake2s.h blake3.h crc32.h crc64.h ed2k.h edonr.h hex.h md4.h md5.h '
    'sha1.h sha_ni.h sha256.h sha512.h sha3.h ripemd-160.h gost12.h gost94.h '
    'has160.h snefru.h tiger.h tth.h torrent.h ustd.h util.h whirlpool.h').split()
RHASH_OBJECTS = [name.removesuffix('.c') + '.o' for name in RHASH_SOURCES]

STATIC_DEV = {'gdbm': '1.26', 'libb2': '0.98.1'}
STATIC_DEV_ARCHIVES = {'gdbm': 'libgdbm.a', 'libb2': 'libb2.a'}
STATIC_DEV_SOURCE = {
    'gdbm': ['src/gdbm.h.in', 'src/gdbmdefs.h', 'src/systems.h'],
    'libb2': ['src/' + name for name in 'blake2.h blake2s-ref.c blake2b-ref.c blake2sp.c blake2bp.c blake2-impl.h blake2-kat.h'.split()],
}
STATIC_DEV_CONFIG = {'gdbm': ['Makefile', 'autoconf.h', 'src/Makefile', 'src/gdbm.h'],
                     'libb2': ['Makefile', 'src/Makefile', 'src/config.h']}

PYTHON_INPUTS = {'python-packaging': '26.4', 'python-pyproject-hooks': '1.3.3',
                 'python-build': '1.6.1', 'python-installer': '1.1.0',
                 'python-flit-core': '4.2.0', 'meson': '1.12.1',
                 'python-setuptools': '84.2.1'}
PYTHON_MODULES = {'python-packaging': 'packaging', 'python-pyproject-hooks': 'pyproject_hooks',
                  'python-build': 'build', 'python-installer': 'installer',
                  'python-flit-core': 'flit_core', 'meson': 'mesonbuild',
                  'python-setuptools': ''}  # This grouped input keeps both module prefixes.
PYTHON_INPUT_FILES = {
    'python-packaging': ('__init__.py _elffile.py _manylinux.py _musllinux.py _parser.py '
                         '_ranges.py _structures.py _tokenizer.py dependency_groups.py direct_url.py '
                         'errors.py licenses/__init__.py licenses/_spdx.py markers.py metadata.py '
                         'py.typed pylock.py ranges.py requirements.py specifiers.py tags.py utils.py '
                         'version.py').split(),
    'python-pyproject-hooks': ('__init__.py _impl.py _in_process/__init__.py '
                              '_in_process/_in_process.py py.typed').split(),
    'python-build': ('__init__.py __main__.py _builder.py _compat/__init__.py '
                     '_compat/importlib.py _compat/tarfile.py _compat/tomllib.py _ctx.py '
                     '_exceptions.py _types.py _util.py env.py py.typed util.py').split(),
    'python-installer': ('__init__.py __main__.py _core.py _scripts/__init__.py '
                         'destinations.py exceptions.py py.typed records.py scripts.py '
                         'sources.py utils.py').split(),
}
# Read literal lists as data, then compare with an independent archive inventory pin.
# No recipe, shell substitution or package code is evaluated by this inspection.
def literal_python_input_files(name, version, count, inventory_pin, empty_pin=None):
    phase = ROOT / 'packages/base' / name / version / 'phases.sh.in'
    text = phase.read_text()
    lists = {}
    for key in ('payloads', 'empty_files'):
        matches = re.findall("^" + key + "='([^']*)'$", text, re.M)
        if len(matches) != 1:
            raise ValueError('missing literal Python input list')
        lists[key] = matches[0].splitlines()
    files = lists['payloads'] + lists['empty_files']
    digest = hashlib.sha256(('\n'.join(sorted(files)) + '\n').encode()).hexdigest()
    if len(files) != count or len(set(files)) != count or digest != inventory_pin:
        raise ValueError(name + ' input inventory differs from the held archive selection')
    if empty_pin is not None:
        digest = hashlib.sha256(('\n'.join(sorted(lists['empty_files'])) + '\n').encode()).hexdigest()
        if digest != empty_pin:
            raise ValueError(name + ' empty inventory differs from the held archive selection')
    return files, lists['empty_files']


PYTHON_INPUT_FILES['python-flit-core'] = (
    '__init__.py _spdx_data.py buildapi.py common.py config.py sdist.py '
    'vendor/README vendor/__init__.py vendor/tomli-1.2.3.dist-info/LICENSE '
    'vendor/tomli-1.2.3.dist-info/METADATA vendor/tomli/__init__.py '
    'vendor/tomli/_parser.py vendor/tomli/_re.py vendor/tomli/_types.py '
    'vendor/tomli/py.typed versionno.py wheel.py').split()
PYTHON_INPUT_FILES['meson'], _ = literal_python_input_files(
    'meson', '1.12.1', 247,
    '928d015eb121929242cc504da7d8c3871134941a4672cd5fac4ae69dda100316')
PYTHON_INPUT_FILES['python-setuptools'], SETUPTOOLS_EMPTY = literal_python_input_files(
    'python-setuptools', '84.2.1', 332,
    'e31d6856ef3d8e3a6fa5b622f7507a4c3efd0af2e0eae52c736b1be53912ba25',
    '9526b3eb1d3e2f51ae1ec0e17b9401e58c89ffea58522c6f600d43e4365c19b7')
PYTHON_INPUT_NOTICES = {'python-packaging': ['LICENSE', 'LICENSE.APACHE', 'LICENSE.BSD'],
                       'python-pyproject-hooks': ['LICENSE'], 'python-build': ['LICENSE'],
                       'python-installer': ['LICENSE'], 'python-flit-core': ['LICENSE'],
                       'meson': ['COPYING'], 'python-setuptools': ['LICENSE']}
PYTHON_INPUT_READMES = {name: 'README.md' if name in ('python-build', 'python-installer', 'meson')
                        else 'README.rst' for name in PYTHON_INPUTS}
PYTHON_INPUT_EMPTY = {name: ['py.typed'] + (['_compat/__init__.py'] if name == 'python-build' else [])
                      for name in PYTHON_INPUTS}
PYTHON_INPUT_EMPTY.update({'python-flit-core': ['vendor/__init__.py'],
                          'meson': ('__init__.py backend/__init__.py cmake/data/__init__.py '
                                    'compilers/mixins/__init__.py dependencies/data/__init__.py '
                                    'templates/__init__.py utils/__init__.py').split(),
                          'python-setuptools': SETUPTOOLS_EMPTY})
PYTHON_INPUT_PREFIX = {name: ('' if name in ('python-flit-core', 'meson') else 'src/') + module
                       for name, module in PYTHON_MODULES.items()}
PYTHON_INPUT_PREFIX['python-setuptools'] = ''
PYTHON_INPUT_NESTED = {
    name: sorted({str(parent) for file in files
                  for parent in Path(PYTHON_INPUT_PREFIX[name], file).parents
                  if str(parent) != '.'}, key=lambda path: (path.count('/'), path))
    for name, files in PYTHON_INPUT_FILES.items()}
INSTALLER_LAUNCHERS = ('t32.exe t64-arm.exe t64.exe t_arm.exe '
                       'w32.exe w64-arm.exe w64.exe w_arm.exe').split()

HARDWARE_DATA = {'hwdata': '0.414', 'smartmontools': '7.5'}
HARDWARE_FILES = {'hwdata': ['pci.ids', 'usb.ids'], 'smartmontools': ['drivedb.h']}
HARDWARE_NOTICES = {'hwdata': ['COPYING', 'LICENSE'], 'smartmontools': ['COPYING', 'AUTHORS']}

TIMEZONE_DATA = {'tzcode': '2026f', 'tzdata': '2026f'}
TIMEZONE_FILES = {
    'tzcode': 'version Makefile zic.c private.h tzfile.h'.split(),
    'tzdata': ('version Makefile africa antarctica asia australasia europe northamerica '
               'southamerica etcetera factory backward iso3166.tab zone.tab '
               'zone1970.tab zonenow.tab ziguard.awk zishrink.awk').split(),
}
DATA_INPUT_FILES = {**HARDWARE_FILES, **TIMEZONE_FILES}
DATA_INPUT_NOTICES = {**HARDWARE_NOTICES, **{name: ['LICENSE'] for name in TIMEZONE_DATA}}
DATA_INPUT_SUBDIR = {name: ('origins/' if name in TIMEZONE_DATA else '') + name
                    for name in DATA_INPUT_FILES}

SHELL_SCRIPTS = {'parallel': '20261122', 'zsh-completions': '0.36.0'}
ZSH_COMPLETIONS = ['_clang-check', '_clang-format', '_clang-tidy', '_cmake', '_shellcheck']
SCRIPT_NOTICES = ['LICENSES/' + name + '.txt' for name in ('GPL-3.0-or-later', 'GFDL-1.3-or-later', 'CC-BY-SA-4.0')]

CALCULATORS = {'bc': '1.08.2'}
CALC_GENERATED = ['bc.c', 'bc.h', 'scan.c', 'libmath.h']
CALC_INPUTS = ['bc/' + f for f in CALC_GENERATED + ['bc.y', 'scan.l', 'libmath.b']] + ['lib/' + f for f in ['number.c', 'getopt.c', 'getopt1.c', 'vfprintf.c']]
CALC_MACROS = ['ENABLE_DC_BANG_SHELL', 'LIBEDIT', 'READLINE']

TERMINAL_DEPS = {'tmux': '3.8a', 'libedit': '20260512-3.1'}

FILE_ADMIN = {'attr': '2.6.0', 'acl': '2.4.0'}
FILE_COMMANDS = {'attr': ['getfattr', 'setfattr'], 'acl': ['getfacl', 'setfacl']}
FILE_HEADERS = {'attr': ['attributes.h', 'error_context.h', 'libattr.h'], 'acl': ['acl.h', 'libacl.h']}
FILE_CONFIG = ['Makefile', 'include/config.h']
FILE_NOTICES = ['doc/COPYING', 'doc/COPYING.LGPL']

LOG_LIBS = {'libestr': '0.1.11', 'libfastjson': '0.99.8'}
LOG_ARCHIVES = {'libestr': 'libestr.a', 'libfastjson': 'libfastjson.a'}
LOG_CONFIG = {'libestr': ['Makefile', 'config.h', 'src/Makefile', 'include/Makefile'],
              'libfastjson': ['Makefile', 'config.h', 'tests/Makefile']}
LOG_BOOTSTRAP = ['configure.ac', 'Makefile.am', 'tests/Makefile.am', 'm4/atomic_operations.m4', 'm4/atomic_operations_64bit.m4']
LOG_GENERATED = ['configure', 'config.h.in', 'Makefile.in', 'tests/Makefile.in']
LOG_HEADERS = {'libestr': ['include/libestr.h'],
               'libfastjson': 'atomic.h json.h json_object.h json_object_iterator.h json_object_private.h json_tokener.h json_util.h'.split()}

BSD_LIBS = {'libmd': '1.3.0', 'libbsd': '0.12.2'}
BSD_ARCHIVES = {'libmd': 'libmd.a', 'libbsd': 'libbsd.a'}
MD_HEADERS = ['include/' + n + '.h' for n in 'md2 md4 md5 rmd160 sha1 sha2 sha3 ripemd sha sha256 sha512'.split()]
MD_HELPERS = ['src/' + n + 'hl.c' for n in 'md2 md4 md5 rmd160 sha1 sha224 sha256 sha384 sha512 sha512_224 sha512_256'.split()] + ['src/helper.c', 'src/libmd.map']
BSD_BASE_HEADERS = ['bsd/sys/' + n + '.h' for n in 'bitstring cdefs endian param poll queue time tree'.split()] + ['bsd/netinet/ip_icmp.h'] + ['bsd/' + n + '.h' for n in 'bitstring bsd inttypes libutil stdio stdlib string unistd wchar'.split()]
BSD_OPTIONAL_HEADERS = {'ERR_H': ['bsd/err.h'], 'BSD_GETOPT': ['bsd/getopt.h'], 'MD5': ['bsd/md5.h'], 'NLIST': ['bsd/nlist.h'], 'READPASSPHRASE': ['bsd/readpassphrase.h'], 'PWCACHE': ['bsd/grp.h', 'bsd/pwd.h'], 'STRINGLIST': ['bsd/stringlist.h'], 'TIMECONV': ['bsd/timeconv.h'], 'VIS': ['bsd/vis.h']}
BSD_HEADERS = BSD_BASE_HEADERS + [p for paths in BSD_OPTIONAL_HEADERS.values() for p in paths]
BSD_CDEFS = b'//#define LIBBSD_SYS_TIME_BITS 0\n//#define LIBBSD_SYS_HAS_TIME64 0\n'

BSD_CONFIG = {'libmd': ['Makefile', 'config.h', 'src/Makefile'], 'libbsd': ['Makefile', 'config.h', 'src/Makefile', 'include/Makefile']}

CLI_LIBS = {'popt': '1.19', 'libpipeline': '1.5.8'}
CLI_CONFIG = {'popt': ['Makefile', 'config.h', 'src/Makefile'],
              'libpipeline': ['Makefile', 'config.h', 'gl/lib/Makefile', 'lib/Makefile']}
CLI_HEADERS = {'popt': 'src/popt.h', 'libpipeline': 'lib/pipeline.h'}
CLI_READMES = {'popt': 'README', 'libpipeline': 'README.md'}
CLI_ARCHIVES = {'popt': 'libpopt.a', 'libpipeline': 'libpipeline.a'}

WEB_LIBS = {'libpsl': '0.23.3', 'libxslt': '1.1.45'}
WEB_CONFIG = {'libpsl': ['Makefile', 'config.h', 'src/Makefile', 'include/Makefile', 'tests/Makefile', 'include/libpsl.h'],
              'libxslt': ['Makefile', 'config.h', 'libxslt/Makefile', 'libxslt/xsltconfig.h']}
PSL_DATA = ['src/suffixes_dafsa.h', 'tests/psl.dafsa', 'tests/psl_ascii.dafsa']
XSLT_HEADERS = ['libxslt/' + n for n in ('xslt.h xsltutils.h pattern.h templates.h variables.h keys.h numbersInternals.h extensions.h extra.h functions.h namespaces.h imports.h attributes.h documents.h preproc.h transform.h transformInternals.h security.h xsltInternals.h xsltexports.h xsltlocale.h').split()]
WEB_NOTICES = {'libpsl': ['COPYING', 'LICENSE', 'src/LICENSE.chromium', 'list/public_suffix_list.dat'],
               'libxslt': ['Copyright']}

IDN_LIBS = {'libidn2': '2.3.8'}
IDN_CONFIG = ['Makefile', 'config.h', 'gl/Makefile', 'unistring/Makefile', 'lib/Makefile', 'lib/idn2.h']
IDN_TABLES = ['lib/data.c', 'lib/tr46map_data.c']
IDN_DATA = ['lib/Idna2008.txt', 'lib/IdnaMappingTable.txt', 'lib/DerivedNormalizationProps.txt']
IDN_NOTICES = ['COPYING', 'COPYING.LESSERv3', 'COPYINGv2', 'COPYING.unicode']

UNICODE_LIBS = {'libiconv': '1.19.1', 'libunistring': '1.5'}
UNICODE_ARCHIVES = {'libiconv': 'libiconv.a', 'libunistring': 'libunistring.a'}
UNICODE_CONFIG = {'libiconv': ['Makefile', 'config.h', 'lib/Makefile', 'lib/config.h', 'include/iconv.h', 'include/iconv.h.inst', 'libcharset/Makefile', 'libcharset/config.h', 'libcharset/lib/Makefile', 'libcharset/include/localcharset.h', 'libcharset/include/libcharset.h.inst'], 'libunistring': ['Makefile', 'config.h', 'lib/Makefile', 'lib/unistring/version.h', 'lib/unistring/woe32dll.h']}
UNICODE_TOP_HEADERS = ['lib/' + n + '.h' for n in ('unitypes unistr uniconv unistdio uniname unictype uniwidth unigbrk uniwbrk unilbrk unimetadata uninorm unicase').split()]
UNICODE_SUB_HEADERS = ['lib/unistring/' + n + '.h' for n in ('stdint localcharset iconveh version woe32dll').split()]
UNICODE_SOURCE_HEADERS = ['lib/unistring/inline.h', 'lib/unistring/cdefs.h']
UNICODE_NOTICES = {'libiconv': ['COPYING', 'COPYING.LIB', 'libcharset/COPYING.LIB'], 'libunistring': ['COPYING', 'COPYING.LIB']}

ARITHMETIC_LIBS = {'gmp': '6.3.0', 'mpfr': '4.2.2', 'libmpc': '1.4.1'}
ARITHMETIC_ARCHIVES = {'gmp': 'libgmp.a', 'mpfr': 'libmpfr.a', 'libmpc': 'libmpc.a'}
ARITHMETIC_CONFIG = {'gmp': ['Makefile', 'config.h', 'gmp.h'], 'mpfr': ['Makefile', 'src/Makefile', 'src/mparam.h'], 'libmpc': ['Makefile', 'config.h', 'src/Makefile', 'src/mpc.h', 'src/mpc-impl.h']}
ARITHMETIC_HEADERS = {'gmp': ['gmp.h'], 'mpfr': ['src/mpfr.h', 'src/mpf2mpfr.h'], 'libmpc': ['src/mpc.h']}
ARITHMETIC_NOTICES = {'gmp': ['COPYING', 'COPYINGv2', 'COPYINGv3', 'COPYING.LESSERv3'], 'mpfr': ['COPYING', 'COPYING.LESSER'], 'libmpc': ['COPYING.LESSER']}

PYTHON_LIBS = {'libffi': '3.8.3', 'mpdecimal': '4.0.1'}
PYTHON_ARCHIVES = {'libffi': 'libffi.a', 'mpdecimal': 'libmpdec.a'}
PYTHON_CONFIG = {'libffi': ['Makefile', 'fficonfig.h', 'include/ffi.h', 'include/ffitarget.h'],
                 'mpdecimal': ['Makefile', 'config.h', 'libmpdec/Makefile', 'libmpdec/mpdecimal.h']}

DEV_LIBS = {'libevent': '2.1.13', 'libuv': '1.53.0',
            'pcre2': '10.49', 'sqlite': '3.55.0', 'libxml2': '2.15.4'}
DEV_ARCHIVES = {'libevent': 'libevent.a', 'libuv': 'libuv.a',
                'pcre2': 'libpcre2-8.a', 'sqlite': 'libsqlite3.a', 'libxml2': 'libxml2.a'}
DEV_GENERATED = {'libevent': ['include/event2/event-config.h'], 'libuv': [],
                 'pcre2': ['interface/pcre2.h', 'src/config.h'], 'libxml2': ['libxml/xmlversion.h']}
DEV_DOCS = {'libevent': 'README.md', 'libuv': 'README.md',
            'pcre2': 'README', 'sqlite': 'README.txt', 'libxml2': 'README.md'}
XML_HEADERS = ['include/libxml/' + name for name in (
    'c14n.h catalog.h chvalid.h debugXML.h dict.h encoding.h '
    'entities.h globals.h hash.h HTMLparser.h HTMLtree.h list.h '
    'nanoftp.h nanohttp.h parser.h parserInternals.h pattern.h relaxng.h '
    'SAX.h SAX2.h schemasInternals.h schematron.h threads.h tree.h '
    'uri.h valid.h xinclude.h xlink.h xmlIO.h xmlautomata.h '
    'xmlerror.h xmlexports.h xmlmemory.h xmlmodule.h xmlreader.h xmlregexp.h '
    'xmlsave.h xmlschemas.h xmlschemastypes.h xmlstring.h xmlunicode.h xmlwriter.h '
    'xpath.h xpathInternals.h xpointer.h'
    ).split()]
HTTP_LIBS = {'brotli': '1.2.1', 'nghttp2': '1.71.0', 'nghttp3': '1.19.0',
             'ngtcp2': '1.27.0'}
HTTP_ARCHIVES = {'brotli': ['libbrotlidec.a', 'libbrotlicommon.a'],
                 'nghttp2': ['libnghttp2.a'], 'nghttp3': ['libnghttp3.a'],
                 'ngtcp2': ['libngtcp2.a']}
HTTP_HEADERS = {'brotli': ['c/include/brotli/' + name + '.h' for name in
                           ('decode', 'port', 'shared_dictionary', 'types')],
                'nghttp2': ['lib/includes/nghttp2/nghttp2.h'],
                'nghttp3': ['lib/includes/nghttp3/nghttp3.h'],
                'ngtcp2': ['lib/includes/ngtcp2/ngtcp2.h']}
HTTP_VERSION = {'nghttp2': 'nghttp2/nghttp2ver.h', 'nghttp3': 'nghttp3/version.h',
                'ngtcp2': 'ngtcp2/version.h'}
TERMINAL_TOOLS = {'ncurses': '6.6', 'zsh': '5.9.2', 'mawk': '1.3.4-20260302'}
SHELL_TOOLS = {'jq': '1.8.2', 'oniguruma': '6.9.10', 'time': '1.10', 'which': '2.23'}
RUST_SEARCH_TOOLS = {'ripgrep': '15.2.0', 'fd': '10.5.0', 'bat': '0.26.1', 'eza': '0.23.5',
                     'hyperfine': '2.0.0', 'procs': '0.14.12', 'bottom': '0.15.0', 'dust': '1.2.8'}
RUST_SEARCH_COMMANDS = {'ripgrep': ['rg'], 'fd': ['fd'], 'bat': ['bat'], 'eza': ['eza'],
                        'hyperfine': ['hyperfine'], 'procs': ['procs'], 'bottom': ['btm'],
                        'dust': ['dust']}
RUST_SEARCH_NOTICES = {'ripgrep': ['LICENSE-MIT', 'COPYING', 'UNLICENSE'],
                       'fd': ['LICENSE-MIT', 'LICENSE-APACHE'],
                       'bat': ['LICENSE-MIT', 'LICENSE-APACHE', 'NOTICE'],
                       'eza': ['LICENSE.txt', 'LICENSES/EUPL-1.2.txt', 'LICENSES/MIT.txt',
                               'LICENSES/CC-BY-4.0.txt'],
                       'hyperfine': ['LICENSE-MIT', 'LICENSE-APACHE'],
                       'procs': ['LICENSE'], 'bottom': ['LICENSE'], 'dust': ['LICENSE']}
RUST_SEARCH_FILES = {
    'ripgrep': ['.cargo/config.toml', 'build.rs', 'crates/core/main.rs'],
    'fd': ['.cargo/config.toml', 'src/main.rs'],
    'bat': ['src/bin/bat/main.rs', 'build/main.rs', 'build/application.rs', 'build/util.rs',
            'build/syntax_mapping.rs', 'src/syntax_mapping/builtins/common/50-bat.toml',
            'assets/syntaxes.bin', 'assets/themes.bin', 'assets/acknowledgements.bin',
            'assets/manual/bat.1.in', 'assets/completions/bat.bash.in', 'assets/completions/bat.fish.in',
            'assets/completions/bat.zsh.in', 'assets/completions/_bat.ps1.in'],
    'eza': ['src/main.rs', 'build.rs', 'rust-toolchain.toml'],
    'hyperfine': ['src/main.rs', 'build.rs', 'src/cli.rs'],
    'procs': ['src/main.rs', 'build.rs', 'src/opt.rs'],
    'dust': ['src/main.rs', 'src/cli.rs', 'build.rs', 'completions/_dust', 'completions/_dust.ps1',
             'completions/dust.bash', 'completions/dust.elv', 'completions/dust.fish',
             'man-page/dust.1'],
    'bottom': ['src/bin/main.rs', 'build.rs', 'src/options/args.rs', '.cargo/config.toml'],
}
RUST_TARGET = 'x86_64-unknown-aether'
GO_SHELL_TOOLS = {'fzf': '0.74.3', 'shfmt': '3.15.0', 'direnv': '2.38.2', 'yq': '4.55.1',
                  'duf': '0.9.1', 'rclone': '1.76.1'}
FZF_EMBEDDED = ['shell/' + path for path in (
    'key-bindings.bash completion.bash key-bindings.zsh completion.zsh '
    'key-bindings.fish key-bindings.nu completion.nu completion.fish').split()] + ['man/man1/fzf.1']
GO_SHELL_FILES = {
    'fzf': ['main.go', *FZF_EMBEDDED],
    'shfmt': ['cmd/shfmt/main.go'],
    'direnv': ['main.go', 'stdlib.sh', 'version.txt', 'internal/cmd/mod.go'],
    'yq': ['yq.go', 'cmd/version.go'],
    'duf': ['main.go', 'filesystems.go', 'mounts.go'],
    'rclone': ['rclone.go', 'VERSION', 'fs/version.go', 'fs/versiontag.go', 'fs/versionsuffix.go',
               'cmd/all/all.go', 'backend/all/all.go', 'backend/onedrive/metadata.md',
               'cmd/bisync/rc.md', 'cmd/gitannex/gitannex.md', 'cmd/gui/dist.tag', 'cmd/gui/dist.zip',
               'cmd/index/index.md', 'cmd/mountlib/mount.md', 'cmd/selfupdate/selfupdate.md',
               'cmd/serve/docker/docker.md', 'cmd/serve/http/favicon.png', 'cmd/serve/s3/serve_s3.md',
               'fs/operations/operationsflags/operationsflags.md', 'lib/http/templates/caddy.json',
               'lib/http/templates/index.html', 'lib/http/templates/index.json',
               'lib/transform/transform.md', 'vfs/vfs.md'],
}
NETTLE_HEADERS = (
    'aes.h arcfour.h arctwo.h asn1.h blowfish.h balloon.h base16.h base64.h bignum.h '
    'buffer.h camellia.h cast128.h cbc.h ccm.h cfb.h chacha.h chacha-poly1305.h ctr.h '
    'curve25519.h curve448.h des.h dsa.h eax.h ecc-curve.h ecc.h ecdsa.h eddsa.h '
    'gcm.h gostdsa.h gosthash94.h hmac.h knuth-lfib.h hkdf.h macros.h cmac.h siv-cmac.h '
    'siv-gcm.h md2.h md4.h md5.h memops.h memxor.h nettle-meta.h nettle-types.h ocb.h '
    'pbkdf2.h pkcs1.h pss.h pss-mgf1.h realloc.h ripemd160.h rsa.h salsa20.h sexp.h '
    'serpent.h sha1.h sha2.h sha3.h slh-dsa.h sm3.h sm4.h streebog.h twofish.h '
    'umac.h yarrow.h xts.h poly1305.h nist-keywrap.h drbg-ctr.h '
).split()
NETTLE_PC_TEMPLATES = {
    'nettle': ('prefix=@prefix@\nexec_prefix=@exec_prefix@\nlibdir=@libdir@\n'
               'includedir=@includedir@\nName: fixture-nettle\nDescription: fixture library\n'
               'Version: @PACKAGE_VERSION@\nLibs: -L${libdir} -lnettle\nCflags: -I${includedir}\n'),
    'hogweed': ('prefix=@prefix@\nexec_prefix=@exec_prefix@\nlibdir=@libdir@\n'
                'includedir=@includedir@\nName: fixture-hogweed\nDescription: fixture companion\n'
                'Version: @PACKAGE_VERSION@\nRequires: @IF_NOT_SHARED@ nettle\n'
                'Requires.private: @IF_SHARED@ nettle\n'
                'Libs: -L${libdir} -lhogweed @IF_NOT_SHARED@ @LIBS@\n'
                'Libs.private: @IF_SHARED@ @LIBS@\nCflags: -I${includedir}\n')
}
NETTLE_METADATA = {
    name: template.replace('@prefix@', '/usr').replace('@exec_prefix@', '${prefix}')
                  .replace('@libdir@', '/usr/lib').replace('@includedir@', '${prefix}/include')
                  .replace('@PACKAGE_VERSION@', '4.0').replace('@IF_NOT_SHARED@', '')
                  .replace('@IF_SHARED@', '#').replace('@LIBS@', '-lgmp').encode()
    for name, template in NETTLE_PC_TEMPLATES.items()
}
PACKAGES = {'nettle': '4.0', 'librelp': '1.15.0', 'libgpg-error': '1.62', 'bash': '5.3', 'coreutils': '9.12', 'logrotate': '3.22.0', **RUST_SEARCH_TOOLS, **GO_SHELL_TOOLS, 'rhash': '1.4.7', **PYTHON_INPUTS, **TIMEZONE_DATA, **HARDWARE_DATA, **ENCODING_LIBS, **STATIC_DEV, **SHELL_SCRIPTS, **CALCULATORS, **TERMINAL_DEPS, **FILE_ADMIN, **LOG_LIBS, **BSD_LIBS, **CLI_LIBS, **WEB_LIBS, **IDN_LIBS, **UNICODE_LIBS, **ARITHMETIC_LIBS, **PYTHON_LIBS, **DEV_LIBS, **HTTP_LIBS, **TERMINAL_TOOLS, **SHELL_TOOLS, **DATA_LIBS, **GENERATORS, **BUILD_TOOLS, **ARCHIVES, **TEXT_TOOLS, **SOURCE_TOOLS, **COMPRESSION, 'lz4': '1.11.1', 'xxhash': '0.8.4',
            'toybox-dev': '0.8.14', 'make': '4.4.1', 'dash': '0.5.13.5', 'toybox': '0.8.14', 'wc': '0.8.14'}
BZIP2_UNITS = 'blocksort.c huffman.c crctable.c randtable.c compress.c decompress.c bzlib.c bzip2.c'.split()
ZSTD_UNITS = '''
lib/common/debug.c lib/common/entropy_common.c lib/common/error_private.c
lib/common/fse_decompress.c lib/common/pool.c lib/common/threading.c lib/common/xxhash.c
lib/common/zstd_common.c lib/compress/fse_compress.c lib/compress/hist.c lib/compress/huf_compress.c
lib/compress/zstd_compress.c lib/compress/zstd_compress_literals.c
lib/compress/zstd_compress_sequences.c lib/compress/zstd_compress_superblock.c
lib/compress/zstd_double_fast.c lib/compress/zstd_fast.c lib/compress/zstd_lazy.c
lib/compress/zstd_ldm.c lib/compress/zstd_opt.c lib/compress/zstd_preSplit.c
lib/compress/zstdmt_compress.c lib/decompress/huf_decompress.c lib/decompress/zstd_ddict.c
lib/decompress/zstd_decompress.c lib/decompress/zstd_decompress_block.c lib/dictBuilder/cover.c
lib/dictBuilder/divsufsort.c lib/dictBuilder/fastcover.c lib/dictBuilder/zdict.c programs/benchfn.c
programs/benchzstd.c programs/datagen.c programs/dibio.c programs/fileio.c programs/fileio_asyncio.c
programs/lorem.c programs/timefn.c programs/util.c programs/zstdcli.c programs/zstdcli_trace.c
'''.split()
DEV_INPUT = """CONFIG_TOYBOX=y
CONFIG_TOYBOX_HELP=y
CONFIG_TOYBOX_HELP_DASHDASH=y
CONFIG_TOYBOX_LSM_NONE=y
CONFIG_TOYBOX_SUID=n
CONFIG_TOYBOX_ZHELP=n
CONFIG_TOYBOX_LIBCRYPTO=n
CONFIG_TOYBOX_LIBZ=n
CONFIG_GREP=y
CONFIG_EGREP=n
CONFIG_FGREP=n
CONFIG_CUT=y
"""
DEV_CONFIG = ''.join(('# ' + line[:-2] + ' is not set' if line.endswith('=n') else line) +
                     '\n' for line in DEV_INPUT.splitlines()) + (
    'CONFIG_TOYBOX_FORK=y\nCONFIG_TOYBOX_UID_SYS=100\nCONFIG_TOYBOX_UID_USR=500\n')
DEV_TABLE = 'APPLET(toybox)\nAPPLET(cut)\nAPPLET(grep)\n'
WC_CONFIG = ('CONFIG_WC=y\nCONFIG_TOYBOX=y\n# CONFIG_TOYBOX_SUID is not set\n'
             'CONFIG_TOYBOX_HELP=y\nCONFIG_TOYBOX_HELP_DASHDASH=y\n'
             'CONFIG_TOYBOX_FLOAT=y\nCONFIG_TOYBOX_FORK=y\n')
STANDALONE = WC_CONFIG.replace('CONFIG_TOYBOX=y', '# CONFIG_TOYBOX is not set')
RECORD_ENV = ('CC', 'CXX', 'CC_FOR_BUILD', 'HOSTCC', 'CFLAGS', 'CPPFLAGS',
              'LDFLAGS', 'CFLAGS_FOR_BUILD', 'CPPFLAGS_FOR_BUILD',
              'CROSS_COMPILE', 'KCONFIG_CONFIG', 'KCONFIG_ALLCONFIG',
              'VERSION', 'NOSTRIP', 'OPTIMIZE', 'LDOPTIMIZE', 'CPUS',
              'NOBUILD', 'GENDIR', 'AR', 'RANLIB', 'SED', 'OUTDIR', 'CONFIG_SITE',
              'JAVA_HOME', 'PYTHON', 'AUTORECONF', 'AUTOCONF', 'AUTOHEADER', 'AUTOMAKE', 'ACLOCAL', 'LIBTOOLIZE', 'M4', 'ac_cv_path_M4', 'LEX', 'YACC', 'CXXFLAGS', 'LIBS',
              'MACHINE', 'ABI', 'CPP_FOR_BUILD', 'GMP_PREFIX', 'MPFR_PREFIX', 'ICONV_PREFIX', 'UNISTRING_PREFIX', 'IDN2_PREFIX', 'ATTR_PREFIX', 'EVENT_PREFIX', 'NROFF', 'AWK', 'LIBEVENT_CORE_CFLAGS', 'LIBEVENT_CORE_LIBS', 'LIBEVENT_CFLAGS', 'LIBEVENT_LIBS', 'LIBTINFO_CFLAGS', 'LIBTINFO_LIBS', 'LIBMD_PREFIX', 'LIBXML2_PREFIX', 'LIBIDN2_CFLAGS', 'LIBIDN2_LIBS', 'LIBXML_CFLAGS', 'LIBXML_LIBS', 'XML_CONFIG', 'PKG_CONFIG', 'CONFIG_SHELL', 'CMAKE_BUILD_PARALLEL_LEVEL', 'CMAKE_TOOLCHAIN_FILE', 'NINJA', 'MAKEFLAGS', 'MFLAGS', 'TINFO_PREFIX', 'BUILD_CPP', 'BUILD_CFLAGS', 'BUILD_CPPFLAGS', 'BUILD_LDFLAGS', 'BUILD_LIBS', 'ax_cv_check_cflags___O3', 'ax_cv_have_ssse3_ext')
RECORD_ENV += ('GNUTLS_CFLAGS', 'GNUTLS_LIBS', 'OPENSSL_CFLAGS', 'OPENSSL_LIBS',
               'PKG_CONFIG_PATH', 'PKG_CONFIG_LIBDIR')
RECORD_ENV += ('GO', 'GOOS', 'GOARCH', 'GOENV', 'GOWORK', 'GOTOOLCHAIN', 'GOPROXY',
               'GOVCS', 'GOFLAGS', 'CGO_ENABLED', 'GOMODCACHE', 'GOCACHE', 'GOTMPDIR',
               'GONOPROXY', 'GOPRIVATE', 'GOCACHEPROG', 'GOSUMDB', 'GONOSUMDB')
RECORD_ENV += ('CARGO', 'CARGO_HOME', 'CARGO_NET_OFFLINE', 'CARGO_INCREMENTAL',
               'CARGO_TARGET_DIR', 'CARGO_BUILD_TARGET', 'CARGO_BUILD_TARGET_DIR',
               'CARGO_BUILD_BUILD_DIR', 'CARGO_BUILD_RUSTC_WRAPPER', 'RUSTC_WRAPPER',
               'RUSTC_WORKSPACE_WRAPPER', 'RUSTFLAGS', 'CARGO_ENCODED_RUSTFLAGS',
               'RIPGREP_BUILD_GIT_HASH', 'BAT_ASSETS_GEN_DIR', 'PROJECT_NAME', 'PROJECT_EXECUTABLE',
               'SHELL_COMPLETIONS_DIR', 'COMPLETION_PATH', 'MAN_PATH', 'BTM_GENERATE',
               'COMPLETION_DIR', 'MANPAGE_DIR', 'BTM_BUILD_RELEASE_CALLER', 'GITHUB_SHA', 'NIGHTLY_VERSION')
RECORDER = '''import json, os, pathlib, sys
row = {'argv': sys.argv[1:], 'cwd': os.getcwd(),
       'environment': {k: os.environ.get(k) for k in %r}}
if sys.argv[-1:] in (['origins-bison-headers'], ['origins-coreutils-headers']):
    row['stdin'] = sys.stdin.read()
with open(os.environ['FIXTURE_LOG'], 'a', encoding='ascii') as stream:
    stream.write(json.dumps(row, sort_keys=True) + '\\n')
if sys.argv[1:2] == ['-x'] and os.environ.get('FIXTURE_TIC_EXIT'):
    sys.exit(int(os.environ['FIXTURE_TIC_EXIT']))
if '-C' in sys.argv and os.environ.get('FIXTURE_FAIL_DIRECTORY') == sys.argv[sys.argv.index('-C') + 1]:
    os.environ['FIXTURE_EXIT'] = '37'
if os.environ.get('FIXTURE_FAIL_TARGET') in sys.argv[1:]:
    os.environ['FIXTURE_EXIT'] = '37'
if os.environ.get('FIXTURE_FAIL_CONFIGURE') and sys.argv[1].endswith('/configure'):
    os.environ['FIXTURE_EXIT'] = '37'
if sys.argv[1:3] == ['-e', 's|@SYSCONFDIR@|/etc|g']:
    if not os.environ.get('FIXTURE_EXIT'):
        data = pathlib.Path(sys.argv[3]).read_text()
        if os.environ.get('FIXTURE_SED_EMPTY'):
            sys.exit(0)
        sys.stdout.write(data if os.environ.get('FIXTURE_SED_RAW') else data.replace('@SYSCONFDIR@', '/etc'))
    sys.exit(int(os.environ.get('FIXTURE_EXIT', '0')))
if sys.argv[1:2] == ['-e'] and 'EXPORT' in sys.argv[2]:
    if not os.environ.get('FIXTURE_EXIT'):
        if os.environ.get('FIXTURE_SED_EMPTY'):
            sys.exit(0)
        data = pathlib.Path(sys.argv[3]).read_text()
        if os.environ.get('FIXTURE_SED_RAW'):
            sys.stdout.write(data)
            sys.exit(0)
        if sys.argv[2] == 's/^EXPORT /extern /':
            data = ''.join('extern ' + line[7:] if line.startswith('EXPORT ') else line for line in data.splitlines(keepends=True))
        else:
            import re
            data = re.sub(r'\\bEXPORT\\b', 'extern', data)
        sys.stdout.write(data)
    sys.exit(int(os.environ.get('FIXTURE_EXIT', '0')))
if os.environ.get('FIXTURE_BUILDER') and not os.environ.get('FIXTURE_EXIT'):
    name = os.environ['FIXTURE_BUILDER']
    if name == 'ninja':
        if sys.argv[1] == '-S':
            choice = sys.argv[-1].removeprefix('-D')
            (pathlib.Path(sys.argv[4]) / 'CMakeCache.txt').write_text(choice)
        else:
            (pathlib.Path(sys.argv[2]) / 'ninja').write_bytes(b'ninja')
    else:
        root = pathlib.Path.cwd()
        if name == 'libfastjson' and sys.argv[1:] == ['-v', '--install']:
            paths = ['configure', 'config.h.in', 'Makefile.in', 'tests/Makefile.in']
        elif sys.argv[1].endswith('/configure'):
            paths = ['Makefile']
            if name in ('time', 'which', 'zsh', 'mawk', 'ncurses'):
                paths.append('config.h')
            if name == 'zsh':
                paths += ['Src/Makefile', 'config.modules', 'Config/defs.mk']
            if name == 'ncurses':
                paths += ['ncurses/Makefile', 'include/Makefile', 'include/ncurses_cfg.h']
            if name == 'bison':
                paths.append('lib/config.h')
            if name in ('flex', 'gperf'):
                paths.append('src/Makefile')
            if name == 'gperf':
                paths.append('lib/Makefile')
            if name == 'libiconv':
                paths = ['Makefile', 'config.h', 'lib/Makefile', 'lib/config.h', 'include/iconv.h', 'include/iconv.h.inst', 'libcharset/Makefile', 'libcharset/config.h', 'libcharset/lib/Makefile', 'libcharset/include/localcharset.h', 'libcharset/include/libcharset.h.inst']
            if name == 'bc':
                paths = ['Makefile', 'lib/Makefile', 'bc/Makefile', 'dc/Makefile', 'config.h']
            if name == 'libtasn1':
                paths = ['config.h', 'Makefile', 'lib/Makefile', 'lib/gl/Makefile', 'lib/includes/libtasn1.h']
            if name == 'gdbm':
                paths = ['Makefile', 'autoconf.h', 'src/Makefile', 'src/gdbm.h']
            if name == 'libb2':
                paths = ['Makefile', 'src/Makefile', 'src/config.h']
            if name == 'nettle':
                paths += ['config.make', 'config.h', 'version.h', 'nettle.pc', 'hogweed.pc']
            if name == 'librelp':
                paths += ['config.h', 'config.log', 'src/Makefile', 'libtool']
            if name == 'libgpg-error':
                paths += ['config.h', 'src/Makefile', 'src/versioninfo.rc', 'libtool']
            if name == 'bash':
                paths += ['config.h', 'builtins/Makefile']
            if name == 'coreutils':
                paths += ['lib/config.h']
                (root / 'src').mkdir()
            if name == 'logrotate':
                paths += ['config.h', 'logrotate.8']
            if name == 'tmux':
                paths = ['Makefile']
            if name == 'libedit':
                paths = ['Makefile', 'config.h', 'src/Makefile']
            if name in ('attr', 'acl'):
                paths = ['Makefile', 'include/config.h']
            if name == 'libestr':
                paths = ['Makefile', 'config.h', 'src/Makefile', 'include/Makefile']
            if name == 'libfastjson':
                paths = ['Makefile', 'config.h', 'tests/Makefile']
            if name in ('libmd', 'libbsd'):
                paths = ['Makefile', 'config.h', 'src/Makefile']
                if name == 'libbsd':
                    paths.append('include/Makefile')
            if name == 'popt':
                paths = ['Makefile', 'config.h', 'src/Makefile']
            if name == 'libpipeline':
                paths = ['Makefile', 'config.h', 'gl/lib/Makefile', 'lib/Makefile']
            if name == 'libpsl':
                paths = ['Makefile', 'config.h', 'src/Makefile', 'include/Makefile', 'tests/Makefile', 'include/libpsl.h']
            if name == 'libxslt':
                paths = ['Makefile', 'config.h', 'libxslt/Makefile', 'libxslt/xsltconfig.h']
            if name == 'libidn2':
                paths = ['Makefile', 'config.h', 'gl/Makefile', 'unistring/Makefile', 'lib/Makefile', 'lib/idn2.h']
            if name == 'libunistring':
                paths = ['Makefile', 'config.h', 'lib/Makefile', 'lib/unistring/version.h', 'lib/unistring/woe32dll.h']
            if name in ('gmp', 'mpfr', 'libmpc'):
                paths = {'gmp': ['Makefile', 'config.h', 'gmp.h'], 'mpfr': ['Makefile', 'src/Makefile', 'src/mparam.h'], 'libmpc': ['Makefile', 'config.h', 'src/Makefile', 'src/mpc.h', 'src/mpc-impl.h']}[name]
            if name == 'libffi':
                paths += ['fficonfig.h', 'include/ffi.h', 'include/ffitarget.h']
            if name == 'mpdecimal':
                paths += ['config.h', 'libmpdec/Makefile', 'libmpdec/mpdecimal.h']
            if name == 'autoconf':
                paths.append('lib/autoconf_version.m4')
            if name == 'libtool':
                paths.append('libtool')
        elif any(arg.startswith('DESTDIR=') for arg in sys.argv):
            assert 'DESTDIR=' + os.environ['STAGEDIR'] in sys.argv
            root = pathlib.Path(os.environ['STAGEDIR']) / 'usr'
            paths = os.environ['FIXTURE_STAGE_FILES'].split()
        else:
            if name == 'bc':
                root = pathlib.Path(sys.argv[sys.argv.index('-C') + 1])
                paths = [sys.argv[-1]]
            elif name == 'tmux':
                paths = ['tmux', 'cmd-parse.c']
            elif name == 'libedit':
                root = pathlib.Path(sys.argv[sys.argv.index('-C') + 1]).parent
                paths = ['src/.libs/libedit.a', 'src/libedit.la'] + ['src/' + f for f in 'vi.h emacs.h common.h fcns.h help.h func.h'.split()]
            elif name in ('attr', 'acl'):
                paths = ['.libs/lib' + name + '.a', '.libs/libmisc.a', 'libmisc.la'] + {'attr': ['getfattr', 'setfattr'], 'acl': ['getfacl', 'setfacl']}[name]
            elif name == 'libgpg-error':
                if sys.argv[-1] == 'libgpg-error.la':
                    paths = ['src/.libs/libgpg-error.a']
                else:
                    paths = ['src/' + f for f in os.environ['FIXTURE_BUILD_FILES'].split()]
            elif name == 'libestr':
                paths = ['src/.libs/libestr.a']
            elif name == 'libfastjson':
                paths = ['.libs/libfastjson.a', '.libs/libfastjson-internal.a', 'libfastjson-internal.la']
            elif name == 'libtasn1':
                part = sys.argv[sys.argv.index('-C') + 1]
                paths = {'lib/gl': ['lib/gl/libgnu.la', 'lib/gl/.libs/libgnu.a'], 'lib': ['lib/.libs/libtasn1.a']}[part]
            elif name in ('gdbm', 'libb2'):
                paths = ['src/.libs/' + ('libgdbm.a' if name == 'gdbm' else 'libb2.a')]
            elif name in ('libmd', 'libbsd'):
                paths = ['src/.libs/' + name + '.a']
            elif name == 'popt':
                paths = ['src/.libs/libpopt.a']
            elif name == 'libpipeline':
                part = sys.argv[sys.argv.index('-C') + 1]
                paths = {'gl/lib': ['gl/lib/libgnu.la', 'gl/lib/.libs/libgnu.a'], 'lib': ['lib/.libs/libpipeline.a']}[part]
            elif name == 'libpsl':
                paths = ['src/.libs/libpsl.a']
            elif name == 'libxslt':
                paths = ['libxslt/.libs/libxslt.a']
            elif name == 'libidn2':
                part = sys.argv[sys.argv.index('-C') + 1]
                paths = {'gl': ['gl/.libs/libgnu.a', 'gl/libgnu.la'], 'unistring': ['unistring/.libs/libunistring.a', 'unistring/libunistring.la'], 'lib': ['lib/.libs/libidn2.a']}[part]
            elif name == 'libiconv' and sys.argv[-1] == 'lib/localcharset.h':
                paths = ['lib/localcharset.h', 'lib/libcharset.h', 'lib/libcharset.a']
            elif name == 'ncurses' and sys.argv[-1] == 'sources':
                paths = ['include/' + f for f in ('curses.h', 'term.h', 'termcap.h', 'unctrl.h', 'ncurses_dll.h')]
            elif name == 'jq' and sys.argv[-1] == 'src/version.h':
                paths = ['src/builtin.inc', 'src/config_opts.inc']
            elif name == 'gperf' and sys.argv[-1] == 'all':
                paths = ['lib/libgp.a']
            elif sys.argv[-1] == 'origins-coreutils-headers':
                paths = ['src/version.h', 'src/version.c', 'src/coreutils.h']
            elif sys.argv[-1] == 'origins-bison-headers':
                paths = []
            else:
                paths = os.environ['FIXTURE_BUILD_FILES'].split()
        for path in paths:
            if path == os.environ.get('FIXTURE_OMIT_OUTPUT'):
                continue
            output = root / path
            output.parent.mkdir(exist_ok=True, parents=True)
            output.write_bytes(path.encode())
            if name in ('attr', 'acl') and path in ('getfattr', 'setfattr', 'getfacl', 'setfacl'):
                output.chmod(0o755)
            if name == 'bc' and path.endswith('Makefile'):
                output.write_text('LIBS = \\nLEXLIB = \\nREADLINELIB = \\nLEX = ' + os.environ['LEX'] + '\\nYACC = ' + os.environ['YACC'] + '\\n')
            if name == 'bc' and path == 'config.h':
                output.write_text(''.join('/* #undef ' + k + ' */\\n' for k in ('ENABLE_DC_BANG_SHELL', 'LIBEDIT', 'READLINE')))
            if name == 'bc' and path in ('bc', 'dc'):
                output.chmod(0o755)
            if name == 'nettle':
                if path == 'config.make':
                    output.write_text(''.join(k + ' = ' + os.environ[k] + '\\n' for k in
                                      ('CC', 'CC_FOR_BUILD', 'AR', 'RANLIB', 'CPPFLAGS', 'LDFLAGS')) +
                                      'PACKAGE_VERSION = 4.0\\nNUMB_BITS = 64\\nLIBS = -lgmp\\n')
                elif path == 'config.h':
                    output.write_text('#define HAVE_LIBGMP 1\\n#define WITH_HOGWEED 1\\n')
                elif path == 'version.h':
                    output.write_text('#define NETTLE_VERSION_MAJOR 4\\n#define NETTLE_VERSION_MINOR 0\\n'
                                      '#define NETTLE_USE_MINI_GMP 0\\n')
                elif path in ('nettle.pc', 'hogweed.pc'):
                    output.write_text(os.environ['FIXTURE_' + path.removesuffix('.pc').upper() + '_PC'])
            if name == 'librelp':
                if path == 'src/Makefile':
                    lines = ''.join(k + ' = ' + os.environ[k] + '\\n'
                                    for k in ('CC', 'AR', 'RANLIB', 'GNUTLS_CFLAGS', 'GNUTLS_LIBS',
                                              'OPENSSL_CFLAGS', 'OPENSSL_LIBS'))
                    output.write_text(lines + 'host_triplet = ' + os.environ['HOST_TRIPLE'] +
                                      '\\nPACKAGE_VERSION = 1.15.0\\n')
                elif path == 'config.h':
                    output.write_text(''.join('#define ' + k + ' 1\\n' for k in
                                      ('ENABLE_TLS', 'ENABLE_TLS_OPENSSL', 'WITH_TLS',
                                       'HAVE_GNUTLS_CERTIFICATE_SET_VERIFY_FUNCTION')))
                elif path == 'config.log':
                    output.write_text("ac_cv_search_pthread_create='none required'\\n"
                                      "ac_cv_search_clock_gettime=-lrt\\nac_cv_search_socket='none required'\\n")
            if name == 'libgpg-error':
                if path == 'src/Makefile':
                    lines = ''.join(k + ' = ' + os.environ[k] + '\\n'
                                    for k in ('CC', 'CC_FOR_BUILD', 'CPP', 'AR', 'RANLIB', 'AWK'))
                    output.write_text(lines + 'host_triplet = ' + os.environ['HOST_TRIPLE'] +
                                      '\\nPACKAGE_VERSION = 1.62\\nEXEEXT_FOR_BUILD = \\nmkheader_opts = --cross\\n')
                elif path == 'config.h':
                    output.write_text('#define USE_POSIX_THREADS 1\\n#define SIZEOF_PTHREAD_MUTEX_T 24\\n')
                elif path in ('src/gpg-error.h', 'src/gpgrt.h'):
                    output.write_text(os.environ['FIXTURE_GPG_HEADER'])
            if name == 'bash':
                if path in ('Makefile', 'builtins/Makefile'):
                    lines = ''.join(k + ' = ' + os.environ[k] + '\\n' for k in ('CC', 'CC_FOR_BUILD', 'AR', 'RANLIB'))
                    if path == 'Makefile':
                        lines += 'Version = 5.3\\nEXEEXT = \\nREADLINE_LIB = \\nHISTORY_LIB = \\nTERMCAP_LIB = \\n'
                    output.write_text(lines)
                elif path == 'bash':
                    output.chmod(0o755)
            if name == 'coreutils':
                if path == 'Makefile':
                    output.write_text(''.join(k + ' = ' + os.environ[k] + '\\n' for k in ('CC', 'AR', 'RANLIB')) +
                                      'EXEEXT = \\nLIB_CRYPTO = \\nLIBGMP = \\nsingle_binary_progs = \\n')
                elif path in ('src/tail', 'src/sort'):
                    output.chmod(0o755)
            if name == 'logrotate':
                if path == 'Makefile':
                    output.write_text(''.join(k + ' = ' + os.environ[k] + '\\n' for k in ('CC', 'CPPFLAGS', 'LDFLAGS')) +
                                      'LIBS = -lpopt ' + os.environ['LIBS'] + '\\n')
                elif path == 'config.h':
                    output.write_text('#define HAVE_LIBPOPT 1\\n/* #undef HAVE_LIBACL */\\n/* #undef HAVE_LIBSELINUX */\\n')
                elif path == 'logrotate':
                    output.chmod(0o755)
            if name == 'tmux' and path == 'Makefile':
                values = {k: os.environ[k] for k in ('LIBEVENT_CORE_CFLAGS', 'LIBEVENT_CORE_LIBS', 'LIBTINFO_CFLAGS', 'LIBTINFO_LIBS', 'YACC')}
                values.update(PKG_CONFIG=os.environ['PKG_CONFIG'] + ' --static', DEFAULT_TERM='screen', sysconfdir='/etc', AM_LDFLAGS='-static', LIBS=os.environ['LIBEVENT_CORE_LIBS'] + ' ' + os.environ['LIBTINFO_LIBS'], DEFS='-DHAVE_EVENT2_EVENT_H=1 -DHAVE_NCURSES_H=1 -DHAVE_FORKPTY=1', AM_CPPFLAGS=os.environ['LIBTINFO_CFLAGS'] + ' ' + os.environ['LIBEVENT_CORE_CFLAGS'])
                output.write_text(''.join(k + ' = ' + v + '\\n' for k,v in values.items()))
            if name == 'libedit' and path in ('Makefile', 'src/Makefile'):
                output.write_text('LIBS = -ltinfo\\n' + '\\n'.join(k + ' = ' + os.environ[k] for k in ('AWK', 'NROFF', 'CPPFLAGS', 'LDFLAGS')) + '\\n')
            if name == 'libedit' and path == 'config.h':
                output.write_text(''.join('#define ' + k + ' 1\\n' for k in ('HAVE_LIBTINFO', 'HAVE_CURSES_H', 'HAVE_TERM_H')))
            if name == 'tmux' and path == 'tmux':
                output.chmod(0o755)
            if name in ('attr', 'acl') and path == 'Makefile':
                output.write_text('LIBS = \\nLTLIBINTL = \\nsysconfdir = /etc\\nSED = ' + os.environ['SED'] + '\\nCPPFLAGS = ' + os.environ['CPPFLAGS'] + ' -DNDEBUG' + '\\n')
            if name in ('attr', 'acl') and path == 'include/config.h':
                output.write_text('#define USE_OPENAT2 1\\n#define UNSAFE_RESTORE_WARNINGS 1\\n' + ('#define HAVE_ATTR_ERROR_CONTEXT_H 1\\n' if name == 'acl' else ''))
            if name == 'libfastjson' and path == 'Makefile':
                output.write_text('LIBS = \\n')
            if name == 'libestr' and path == 'src/Makefile':
                output.write_text('LIBS = \\nrt_libs = \\n')
            if name == 'libbsd' and path == 'src/Makefile':
                output.write_text('CPPFLAGS = ' + os.environ['CPPFLAGS'] + '\\nLIBS = ' + os.environ['LIBMD_PREFIX'] + '/lib/libmd.a\\nMD5_LIBS = \\nLIBBSD_LIBS = \\n')
            if name == 'libbsd' and path == 'include/Makefile':
                output.write_text('LIBBSD_SYS_TIME_BITS = 64\\nLIBBSD_SYS_HAS_TIME64 = 1\\n')
            if name == 'libbsd' and path == 'config.h':
                output.write_text(''.join('#define LIBBSD_ABI_' + n + ' 1\\n' for n in 'ERR_H BSD_GETOPT MD5 NLIST READPASSPHRASE PWCACHE STRINGLIST TIMECONV VIS'.split()) + '#define LIBBSD_SYS_TIME_BITS 64\\n#define LIBBSD_SYS_HAS_TIME64 1\\n')
            if name == 'libtasn1' and path == 'lib/Makefile':
                output.write_text('SED = ' + os.environ['SED'] + '\\nLIBS = \\nYACC = false\\n')
            if name in ('gdbm', 'libb2') and path == 'src/Makefile':
                text = 'SED = ' + os.environ['SED'] + '\\nLIBS = \\n'
                if name == 'gdbm':
                    text += 'LTLIBINTL = \\nLTRT = \\n'
                else:
                    text += 'CFLAGS = ' + os.environ['CFLAGS'] + ' $(OPENMP_CFLAGS)\\nOPENMP_CFLAGS = \\nlibb2_la_SOURCES = blake2s-ref.c ' + chr(92) + '\\n'
                output.write_text(text)
            if name == 'libmd' and path == 'src/Makefile':
                output.write_text('SED = ' + os.environ['SED'] + '\\nLIBS = \\n')
            if name == 'libpipeline' and path == 'config.h':
                output.write_text('#define SHELL "/bin/sh"\\n')
            if name == 'popt' and path == 'config.h':
                output.write_text('#define HAVE_ICONV 1\\n')
            if name == 'popt' and path == 'src/Makefile':
                output.write_text('LIBICONV = ' + os.environ['ICONV_PREFIX'] + '/lib/libiconv.a\\nLTLIBINTL = \\nLIBS = \\n')
            if name == 'libpsl' and path == 'config.h':
                output.write_text('#define WITH_LIBIDN2 1\\n#define ENABLE_BUILTIN 1\\n')
            if name == 'libpsl' and path == 'src/Makefile':
                output.write_text('LIBICONV = ' + os.environ['ICONV_PREFIX'] + '/lib/libiconv.a\\n' +
                                  'LIBUNISTRING = ' + os.environ['UNISTRING_PREFIX'] + '/lib/libunistring.a\\n' +
                                  'LIBIDN2_LIBS = ' + os.environ['LIBIDN2_LIBS'] + '\\nruntime_CFLAGS = ' + os.environ['LIBIDN2_CFLAGS'] + '\\nLTLIBINTL = \\n')
            if name == 'libxslt' and path == 'libxslt/Makefile':
                output.write_text('LIBXML_LIBS = ' + os.environ['LIBXML_LIBS'] + '\\nLIBXML_CFLAGS = ' + os.environ['LIBXML_CFLAGS'] + '\\nWITH_MODULES = 0\\n')
            if name == 'libidn2' and path.endswith('Makefile'):
                output.write_text('LIBICONV = ' + os.environ['ICONV_PREFIX'] + '/lib/libiconv.a\\n' +
                                  'LIBUNISTRING = ' + os.environ['UNISTRING_PREFIX'] + '/lib/libunistring.a\\n' +
                                  'HAVE_LIBUNISTRING = yes\\nLTLIBINTL = \\n')
            if name == 'libunistring' and path == 'lib/Makefile':
                output.write_text('LIBICONV = ' + os.environ['ICONV_PREFIX'] + '/lib/libiconv.a\\n')
            if name == 'which' and path == 'config.h':
                output.write_text('#define NEED_XMALLOC 1')
            if name == 'zsh' and path == 'config.h':
                output.write_text('#define MULTIBYTE_SUPPORT 1\\n#define HAVE_TIGETFLAG 1\\n')
            if name == 'zsh' and path == 'Config/defs.mk':
                output.write_text('LIBS            = ' + os.environ['LIBS'] + '\\n')
            if name == 'ncurses' and path == 'include/ncurses_cfg.h':
                output.write_text('#define NCURSES_WIDECHAR 0\\n')
            if name == 'ncurses' and path == 'ncurses/Makefile':
                output.write_text('MODEL = normal\\nLIBRARIES = ../lib/libtinfo.a\\n')
            if name == 'mawk' and path == 'Makefile':
                output.write_text('BUILD_CC = ' + os.environ['CC_FOR_BUILD'] + '\\n')
            if name == 'mpdecimal' and path == 'libmpdec/mpdecimal.h':
                output.write_text('#define MPD_CONFIG_64 1\\n')
            if name == 'mawk' and path == 'config.h':
                output.write_text('#define LOCAL_REGEXP 1\\n')
            if name == 'jq' and path == 'Makefile':
                prefix = os.environ['ONIG_PREFIX']
                dec = ' -DUSE_DECNUM=1' if '--enable-decnum=yes' in sys.argv else ''
                output.write_text('\\n'.join([
                    '#am__append_10 = vendor/oniguruma/src/.libs/libonig.la',
                    '#SUBDIRS = vendor/oniguruma', 'onig_CFLAGS = -I' + prefix + '/include',
                    'onig_LDFLAGS = -L' + prefix + '/lib', 'DEFS = -DHAVE_LIBONIG=1' + dec]))
            if name == 'bison' and path.startswith('share/bison/'):
                output.chmod(0o644)  # Upstream INSTALL_DATA uses -m 644.
            if path.startswith('bin/') or path.endswith(('/install-sh', '/missing', '/compile', '/ltmain.sh', '/configure')):
                output.chmod(0o755)
if os.environ.get('FIXTURE_LIBRARY') and not os.environ.get('FIXTURE_EXIT'):
    name = os.environ['FIXTURE_LIBRARY']
    if sys.argv[1] == '-S':
        build = pathlib.Path(sys.argv[4])
        (build / 'CMakeCache.txt').write_text('fixture')
        if name == 'libcbor':
            lines = ['CMAKE_TOOLCHAIN_FILE:FILEPATH=' + os.environ['CMAKE_TOOLCHAIN_FILE'], 'CMAKE_MAKE_PROGRAM:FILEPATH=' + os.environ['NINJA'], 'CMAKE_ARCHIVE_OUTPUT_DIRECTORY:PATH=' + str(build / 'out'), 'DPKG_CMD:STRING=OFF', 'CMAKE_BUILD_TYPE:STRING=Release', 'CMAKE_C_STANDARD:STRING=99']
            lines += [k + ':BOOL=OFF' for k in 'BUILD_SHARED_LIBS BUILD_TESTING WITH_TESTS WITH_EXAMPLES WITH_BENCHMARKS SANITIZE COVERAGE HUGE_FUZZ PRINT_FUZZ CMAKE_INTERPROCEDURAL_OPTIMIZATION CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELEASE'.split()]
            lines += [k + ':BOOL=ON' for k in ('FETCHCONTENT_FULLY_DISCONNECTED', 'FETCHCONTENT_UPDATES_DISCONNECTED')]
            (build / 'CMakeCache.txt').write_text('\\n'.join(lines) + '\\n')
        if os.environ.get('FIXTURE_HTTP_VERSION'):
            version = build / 'lib/includes' / os.environ['FIXTURE_HTTP_VERSION']
            version.parent.mkdir(parents=True)
            version.write_bytes(b'target version')
        if os.environ.get('FIXTURE_DEV_GENERATED'):
            for header in os.environ['FIXTURE_DEV_GENERATED'].split():
                if header == os.environ.get('FIXTURE_OMIT_OUTPUT'):
                    continue
                path = build / header
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b'target header')
        if name == 'libcbor':
            (build / 'build.ninja').write_bytes(b'fixture')
        if name == 'libzip':
            (build / 'zipconf.h').write_text('#define ZIP_STATIC')
        elif name == 'expat':
            (build / 'expat_config.h').write_bytes(b'target config')
        elif name == 'libarchive':
            enabled = '-DENABLE_ZLIB=ON' in sys.argv and not os.environ.get('FIXTURE_NO_ZLIB')
            (build / 'config.h').write_text('#define HAVE_LIBZ 1' if enabled else '/* #undef HAVE_LIBZ */')
    elif sys.argv[1] == '--build':
        out = pathlib.Path(sys.argv[2]) / 'out'
        out.mkdir(exist_ok=True)
        archive = os.environ.get('FIXTURE_ARCHIVE', name + '.a')
        for archive in os.environ.get('FIXTURE_HTTP_ARCHIVES', archive).split():
            if archive != os.environ.get('FIXTURE_OMIT_OUTPUT'):
                (out / archive).write_bytes(name.encode())
if os.environ.get('FIXTURE_RUST') and not os.environ.get('FIXTURE_EXIT'):
    output = pathlib.Path(sys.argv[sys.argv.index('--target-dir') + 1]) / sys.argv[sys.argv.index('--target') + 1] / 'release' / sys.argv[sys.argv.index('--bin') + 1]
    if output.name == 'dust':
        for path in ('completions/dust.bash', 'man-page/dust.1'):
            pathlib.Path(path).write_bytes(b'generated')
    if str(output) != os.environ.get('FIXTURE_OMIT_OUTPUT'):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(b'rust command')
if os.environ.get('FIXTURE_GO') and not os.environ.get('FIXTURE_EXIT'):
    output = pathlib.Path(sys.argv[sys.argv.index('-o') + 1])
    if str(output) != os.environ.get('FIXTURE_OMIT_OUTPUT'):
        output.write_bytes(b'go command')
if os.environ.get('FIXTURE_RHASH') and not os.environ.get('FIXTURE_EXIT'):
    output = sys.argv[2] if sys.argv[1] == 'rcs' else sys.argv[sys.argv.index('-o') + 1]
    if output != os.environ.get('FIXTURE_OMIT_OUTPUT'):
        pathlib.Path(output).write_bytes(b'rhash archive' if sys.argv[1] == 'rcs' else b'rhash object')
if os.environ.get('FIXTURE_SQLITE') and not os.environ.get('FIXTURE_EXIT'):
    if sys.argv[1] == 'rcs':
        if os.environ.get('FIXTURE_SQLITE_AR_EXIT'):
            sys.exit(int(os.environ['FIXTURE_SQLITE_AR_EXIT']))
        pathlib.Path(sys.argv[2]).write_bytes(b'sqlite')
    elif '-o' in sys.argv:
        pathlib.Path(sys.argv[sys.argv.index('-o') + 1]).write_bytes(b'sqlite object')
if os.environ.get('FIXTURE_TIC') and '-o' in sys.argv and not os.environ.get('FIXTURE_EXIT'):
    out = pathlib.Path(sys.argv[sys.argv.index('-o') + 1])
    for name in ('d/dumb', 'v/vt100', 'x/xterm-256color'):
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(name.encode())
if os.environ.get('FIXTURE_TEXT') and not os.environ.get('FIXTURE_EXIT'):
    for output in json.loads(os.environ['FIXTURE_TEXT']).get(sys.argv[-1], []):
        pathlib.Path(output).write_bytes(output.encode())
if sys.argv[-1:] in (['src'], ['sed/sed']) and not os.environ.get('FIXTURE_EXIT'):
    for output in os.environ.get('FIXTURE_COMMANDS', '').split():
        pathlib.Path(output).write_bytes(output.encode())
if os.environ.get('FIXTURE_COMPRESSION'):
    outputs = {'bzip2': 'bzip2', 'bzip2recover': 'bzip2recover', 'zstd': 'zstd',
               'gzip': 'gzip', 'all': 'src/xz/xz'}
    if sys.argv[-1] in outputs and not os.environ.get('FIXTURE_EXIT'):
        pathlib.Path(outputs[sys.argv[-1]]).write_bytes(sys.argv[-1].encode())
if os.environ.get('FIXTURE_OUTPUT'):
    pathlib.Path(os.environ['FIXTURE_OUTPUT']).write_bytes(b'command')
if os.environ.get('FIXTURE_PARTIAL'):
    pathlib.Path(os.environ['FIXTURE_PARTIAL']).write_bytes(b'partial')
if sys.argv[1:] == ['scripts/genconfig.sh', '-n'] and 'RAW_CONFIG' in os.environ:
    pathlib.Path('.config').write_text(os.environ['RAW_CONFIG'])
if '-E' in sys.argv:
    sys.stdout.write(os.environ['TABLE'])
    sys.exit(int(os.environ.get('CPP_EXIT', '0')))
sys.exit(int(os.environ.get('FIXTURE_EXIT', '0')))
''' % (RECORD_ENV,)


class PhaseFixture:
    def __init__(self, package):
        self.root = Path(tempfile.mkdtemp(prefix='origins-jq-' if package in ('jq', 'bash', 'nettle', 'librelp', 'libgpg-error', 'logrotate', 'coreutils') or package in TERMINAL_TOOLS or package == 'acl' or package in TERMINAL_DEPS or package in CALCULATORS else 'origins recipe-')).resolve()
        self.package = package
        self.source = self.root / 'work/source'
        self.source.mkdir(parents=True)
        self.material = self.root / 'recipe'
        (self.material / 'files').mkdir(parents=True)
        (self.material / 'files/gpl-2.0.txt').write_bytes(b'synthetic GPL notice\n')
        (self.material / 'miniconfig').write_bytes(b'synthetic config\n')
        (self.source / 'COPYING').write_bytes(b'synthetic dash notice\n')
        (self.source / 'LICENSE').write_bytes(b'synthetic toybox notice\n')
        (self.source / 'toybox').write_bytes(b'synthetic artifact\x00\xff')
        self.log = self.root / 'events.jsonl'
        self.tool = self.root / 'record tool'
        self.tool.write_text('#!' + sys.executable + '\n' + RECORDER)
        self.tool.chmod(0o700)
        self.stage = self.root / 'stage' / package
        self.recipe = ROOT / 'packages/base' / package / PACKAGES[package]
        if package == 'toybox-dev':
            (self.source / '.config').write_text(DEV_CONFIG)
            (self.material / 'miniconfig').write_text(DEV_INPUT)
        if package == 'wc':
            (self.source / '.config').write_text(STANDALONE)
        self.env = {'PATH': os.defpath, 'LANG': 'C', 'LC_ALL': 'C',
                    'ROOT': str(self.root), 'WRKDIR': str(self.root / 'work'),
                    'STAGEDIR': str(self.stage),
                    'ORIGINS_PACKAGE_DIR': str(self.material),
                    'FIXTURE_LOG': str(self.log), 'MAKE': str(self.tool),
                    'BUILD_SHELL': str(self.tool),
                    'BASH_FOR_BUILD': str(self.tool),
                    'CC': '/uninvoked/target-cc', 'CXX': 'false',
                    'AR': '/uninvoked/target-ar',
                    'RANLIB': '/uninvoked/target-ranlib',
                    'CC_FOR_BUILD': '/uninvoked/generator-cc',
                    'HOSTCC': '/uninvoked/host-cc', 'SED': '/uninvoked/sed',
                    'BUILD_TRIPLE': 'build-fixture',
                    'HOST_TRIPLE': 'target-fixture',
                    'CFLAGS': '-Ipath with spaces', 'CPPFLAGS': '',
                    'LDFLAGS': '-Ltarget only', 'CFLAGS_FOR_BUILD': '-Og',
                    'CPPFLAGS_FOR_BUILD': '-Igenerator only',
                    'OPTIMIZE': '-Os', 'LDOPTIMIZE': '', 'CPUS': '2'}

    def events(self):
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def run(self, *arguments, changes=None, omit=()):
        env = dict(self.env)
        env.update(changes or {})
        for name in omit:
            env.pop(name, None)
        command = [shutil.which('sh'), str(self.recipe / 'phases.sh.in'),
                   *arguments]
        process = subprocess.Popen(command, cwd=self.root, env=env,
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE,
                                   start_new_session=True)
        try:
            stdout, stderr = process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass  # Group exited at the deadline; still collect the child.
            stdout, stderr = process.communicate()
            (self.root / 'timeout.stdout').write_bytes(stdout)
            (self.root / 'timeout.stderr').write_bytes(stderr)
            raise
        index = len(list(self.root.glob('phase-*.json')))
        (self.root / f'phase-{index}.stdout').write_bytes(stdout)
        (self.root / f'phase-{index}.stderr').write_bytes(stderr)
        (self.root / f'phase-{index}.json').write_text(json.dumps({
            'command': command, 'environment': env,
            'exit_code': process.returncode}, sort_keys=True) + '\n')
        return subprocess.CompletedProcess(command, process.returncode,
                                           stdout, stderr)


@contextmanager
def fixture(package):
    case = PhaseFixture(package)
    try:
        yield case
    except BaseException:
        print('Retained synthetic recipe fixture: ' + str(case.root),
              file=sys.stderr)
        raise
    else:
        shutil.rmtree(case.root)


BUILD_FILES = {
    'pkgconf': 'pkgconf',
    'ninja': 'ninja',
    'autoconf': ('bin/autoconf bin/autoheader bin/autom4te bin/autoreconf bin/autoscan '
                 'bin/autoupdate bin/ifnames lib/autom4te.cfg lib/autoconf/autoconf.m4f '
                 'lib/m4sugar/m4sugar.m4f lib/m4sugar/m4sh.m4f lib/autotest/autotest.m4f '
                 'lib/autoscan/autoscan.list'),
    'automake': 'bin/automake bin/aclocal lib/Automake/Config.pm',
    'libtool': 'libtool libtoolize',
}
STAGE_FILES = {
    'autoconf': ('bin/autoconf bin/autoheader bin/autom4te bin/autoreconf bin/autoscan '
                 'bin/autoupdate bin/ifnames share/autoconf/autom4te.cfg '
                 'share/autoconf/autoconf/autoconf.m4f share/autoconf/Autom4te/FileUtils.pm '
                 'share/autoconf/autoconf_version.m4 share/autoconf/m4sugar/m4sugar.m4 '
                 'share/autoconf/m4sugar/m4sugar.m4f share/autoconf/m4sugar/m4sh.m4f '
                 'share/autoconf/autotest/autotest.m4f share/autoconf/autoscan/autoscan.list '
                 'share/autoconf/build-aux/install-sh'),
    'automake': ('bin/automake bin/aclocal bin/automake-1.20 bin/aclocal-1.20 '
                 'share/automake-1.20/Automake/Config.pm share/automake-1.20/am/header-vars.am '
                 'share/automake-1.20/install-sh share/aclocal-1.20/init.m4 '
                 'share/automake-1.20/COPYING share/aclocal/README'),
    'libtool': ('bin/libtool bin/libtoolize share/aclocal/libtool.m4 '
                'share/libtool/build-aux/ltmain.sh share/libtool/configure '
                'share/libtool/ltdl.h share/libtool/COPYING.LIB'),
}


GENERATOR_SUPPORT = {
    'gperf': [],
    'flex': ['src/FlexLexer.h'],
    're2c': ['include/syntax/' + lang for lang in
             'c d go haskell java js ocaml python rust swift v zig'.split()]
            + ['include/unicode_' + group + '.re' for group in ('blocks', 'categories', 'properties')],
    'bison': ['share/bison/' + path for path in
              ('README.md bison-default.css skeletons/bison.m4 skeletons/yacc.c '
               'm4sugar/m4sugar.m4 xslt/bison.xsl').split()],
}


def generator_inputs(case):
    name = case.package
    tool = str(case.tool)
    case.env.update(CXX=tool, CXXFLAGS='-O2', PYTHON=tool, M4=tool, LEX=tool, YACC=tool,
                    JAVA_HOME='/unwanted', FIXTURE_BUILDER=name,
                    FIXTURE_BUILD_FILES='re2c' if name == 're2c' else 'src/' + name,
                    FIXTURE_STAGE_FILES=' '.join(GENERATOR_SUPPORT['bison']))
    files = {'gperf': [], 'flex': ['src/scan.c', 'src/parse.c', 'src/parse.h'],
             'bison': ['src/' + path for path in
                       'parse-gram.c parse-gram.h scan-code.c scan-gram.c scan-skel.c'.split()],
             're2c': ['bootstrap/src/parse/lexer.cc', 'bootstrap/src/parse/parser.cc',
                      'bootstrap/src/msg/help_re2c.cc']}[name]
    if name != 'bison':
        files += GENERATOR_SUPPORT[name]
    manual = ('bootstrap/' if name == 're2c' else '') + 'doc/' + name + '.1'
    for item in ['configure', manual, *files]:
        path = case.source / item
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(item.encode())


def builder_inputs(case):
    name = case.package
    tool = str(case.tool)
    case.env.update(PERL=tool, M4=tool, AUTOCONF=tool, AUTOM4TE=tool, SED=tool,
                    FIXTURE_BUILDER=name, FIXTURE_BUILD_FILES=BUILD_FILES[name],
                    FIXTURE_STAGE_FILES=STAGE_FILES.get(name, ''))
    if name == 'ninja':
        toolchain = case.root / 'SDK tools.cmake'
        toolchain.write_bytes(b'fixture')
        case.env.update(CMAKE=tool, CMAKE_TOOLCHAIN_FILE=str(toolchain))
    files = {
        'pkgconf': 'configure AUTHORS man/pkgconf.1',
        'ninja': 'CMakeLists.txt src/depfile_parser.cc src/lexer.cc doc/manual.asciidoc',
        'libtool': 'configure libltdl/COPYING.LIB doc/libtool.1 doc/libtoolize.1',
        'autoconf': ('configure COPYING.EXCEPTION COPYINGv3 man/autoconf.1 man/autoheader.1 '
                     'man/autom4te.1 man/autoreconf.1 man/autoscan.1 man/autoupdate.1 man/ifnames.1'),
        'automake': ('configure lib/COPYING doc/automake.info doc/automake.info-1 '
                     'doc/automake.info-2 doc/automake.info-3 doc/automake-history.info'),
    }
    for directory in ('bin', 'lib/Automake', 'lib/autoconf', 'lib/m4sugar', 'lib/autotest', 'lib/autoscan'):
        if name in ('autoconf', 'automake'):
            (case.source / directory).mkdir(parents=True)
    for file in files[name].split():
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def archive_inputs(case):
    name = case.package
    if name == 'tar':
        for folder in ('gnu', 'lib', 'src'):
            (case.source / folder).mkdir()
        case.env['FIXTURE_COMMANDS'] = 'src/tar'
        files = ['configure', 'Makefile', 'doc/tar.1']
    else:
        toolchain = case.root / 'target toolchain.cmake'
        toolchain.write_bytes(b'fixture')
        case.env.update(CMAKE=str(case.tool), CMAKE_TOOLCHAIN_FILE=str(toolchain),
                        FIXTURE_LIBRARY=name)
        files = ['CMakeLists.txt']
        if name in DATA_LIBS:
            case.env['FIXTURE_ARCHIVE'] = 'lib' + name.removeprefix('lib') + '.a'
            files += DATA_HEADERS[name] + [DATA_NOTICES[name], 'ReadMe.md' if name == 'libyaml' else 'README.md']
            if name == 'utf8proc':
                files.append('utf8proc_data.c')
        elif name == 'libarchive':
            files += ['libarchive/archive.h', 'libarchive/archive_entry.h', 'libarchive/libarchive.3']
        else:
            files += ['lib/zip.h', 'man/libzip.man']
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def encoding_lib_inputs(case):
    name = case.package
    if name == 'libtasn1':
        (case.source / 'lib/gl').mkdir(parents=True)
        case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool),
                        RANLIB=str(case.tool), SED=str(case.tool))
        files = ['configure', 'COPYING', 'COPYING.LESSERv2', 'README']
    else:
        toolchain = case.root / 'target.cmake'
        toolchain.write_text('synthetic owner SDK')
        case.env.update(CMAKE=str(case.tool), NINJA=str(case.tool), CMAKE_TOOLCHAIN_FILE=str(toolchain),
                        FIXTURE_LIBRARY=name, FIXTURE_ARCHIVE='libcbor.a',
                        FIXTURE_DEV_GENERATED='cbor/configuration.h src/cbor/cbor_export.h')
        files = CBOR_NOTICES + ['README.md']
    for file in files + ENCODING_SOURCE[name]:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def rust_search_inputs(case):
    case.env.update(CARGO=str(case.tool), FIXTURE_RUST='1')
    work = case.source.parent
    (work / 'cargo-home').mkdir()
    (work / 'notices.txt').write_bytes(b'owner dependency notices')
    files = ['Cargo.toml', 'Cargo.lock', 'README.md',
             *RUST_SEARCH_FILES[case.package], *RUST_SEARCH_NOTICES[case.package]]
    for name in files:
        path = case.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(name.encode())
    (case.source / 'Makefile').write_text('$(error upstream Makefile must remain inert)\n')


def go_shell_inputs(case):
    case.env.update(GO=str(case.tool), FIXTURE_GO='1')
    work = case.source.parent
    (work / 'modules').mkdir()
    (work / 'notices.txt').write_bytes(b'owner dependency notices')
    license_file = 'COPYING' if case.package == 'rclone' else 'LICENSE'
    files = ['go.mod', 'go.sum', license_file, 'README.md', *GO_SHELL_FILES[case.package]]
    if case.package == 'rclone':
        for directory, count in [('backend/s3/provider', 58), ('docs/data/backends', 70)]:
            files.extend(f'{directory}/{i}.yaml' for i in range(count))
    for name in files:
        path = case.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(name.encode())
    if case.package == 'rclone':
        (case.source / 'VERSION').write_bytes(b'v1.76.1\n')
    if case.package == 'direnv':
        (case.source / 'version.txt').write_bytes(b'2.38.2\n')
    # The phase must not consult Make or execute the command/source fixtures.
    (case.source / 'Makefile').write_text('$(error source Makefile must remain inert)\n')


def rhash_inputs(case):
    case.env.update(CC=str(case.tool), AR=str(case.tool), FIXTURE_RHASH='1')
    library = case.source / 'librhash'
    library.mkdir()
    for name in RHASH_SOURCES + RHASH_HEADERS:
        (library / name).write_bytes(name.encode())
    (case.source / 'COPYING').write_bytes(b'root COPYING')
    (case.source / 'README.md').write_bytes(b'root README.md')
    # Neither configure nor Make may be evaluated, and library-local docs are decoys.
    (case.source / 'configure').write_text('exit 99\n')
    (library / 'Makefile').write_text('$(error upstream Makefile must remain inert)\n')
    (library / 'COPYING').write_bytes(b'wrong library COPYING')
    (library / 'README.md').write_bytes(b'wrong library README.md')


def static_dev_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool),
                    RANLIB=str(case.tool), SED=str(case.tool))
    files = ['configure', 'COPYING'] + STATIC_DEV_SOURCE[name]
    if name == 'gdbm':
        files.append('README')
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def python_input_sources(case):
    name = case.package
    base = PYTHON_INPUT_PREFIX[name]
    base = base + '/' if base else ''
    empty = {base + f for f in PYTHON_INPUT_EMPTY[name]}
    for file in [base + f for f in PYTHON_INPUT_FILES[name]] + PYTHON_INPUT_NOTICES[name] + [PYTHON_INPUT_READMES[name]]:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b'' if file in empty else ('synthetic ' + file + '\n').encode())
    (case.source / base / 'unselected.py').write_bytes(b'unselected module')
    if name == 'python-installer':
        for launcher in INSTALLER_LAUNCHERS:
            (case.source / base / '_scripts' / launcher).write_bytes(b'synthetic Windows launcher')
    if name == 'meson':
        (case.source / base / 'scripts/cmd_or_ps.ps1').write_bytes(b'synthetic Windows helper')
    if name == 'python-setuptools':
        omitted = ['setuptools/' + prefix + suffix for prefix in ('cli', 'gui')
                   for suffix in ('-32.exe', '-64.exe', '-arm64.exe', '.exe')]
        omitted += ['setuptools/launcher manifest.xml', 'setuptools/_vendor/ruff.toml',
                    'setuptools/tests/unselected.py', 'distutils-precedence.pth']
        for file in omitted:
            path = case.source / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b'synthetic excluded input')


def data_input_sources(case):
    name = case.package
    for file in DATA_INPUT_FILES[name] + DATA_INPUT_NOTICES[name] + ['README']:
        data = b'2026f\n' if name in TIMEZONE_DATA and file == 'version' else ('synthetic ' + file + '\n').encode()
        (case.source / file).write_bytes(data)
    if name in TIMEZONE_DATA:
        extra = ['backzone', 'leapseconds', 'leap-seconds.list'] if name == 'tzdata' else ['localtime.c']
        for file in extra + ['unselected']:
            (case.source / file).write_bytes(b'unselected input')



def shell_script_inputs(case):
    name = case.package
    files = (['src/parallel', *SCRIPT_NOTICES, 'src/parallel.1'] if name == 'parallel' else
             ['LICENSE', 'README.md'] + ['src/' + item for item in ZSH_COMPLETIONS])
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(('synthetic ' + file + '\n').encode())


def calculator_inputs(case):
    tool = case.root / 'bound-tool'
    tool.write_bytes(case.tool.read_bytes())
    tool.chmod(0o700)
    case.env.update(FIXTURE_BUILDER='bc', CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool), LEX=str(tool), YACC=str(tool))
    for file in ['configure', 'COPYING', 'COPYING.LIB', 'doc/bc.1', 'doc/dc.1', 'dc/dc.c', *CALC_INPUTS]:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def recording_tools(case, *keys):
    for key in keys:
        tool = case.root / key.lower()
        tool.write_bytes(case.tool.read_bytes())
        tool.chmod(0o700)
        case.env[key] = str(tool)


def nettle_inputs(case):
    recording_tools(case, 'CC', 'CC_FOR_BUILD', 'AR', 'RANLIB', 'BUILD_SHELL', 'MAKE')
    case.env.update(FIXTURE_BUILDER='nettle', FIXTURE_BUILD_FILES='libnettle.a libhogweed.a',
                    HOST_TRIPLE='fixture-unknown-aether', CFLAGS='-O2', CPPFLAGS='', LDFLAGS='',
                    FIXTURE_NETTLE_PC=NETTLE_METADATA['nettle'].decode(),
                    FIXTURE_HOGWEED_PC=NETTLE_METADATA['hogweed'].decode())
    inputs = []
    for name in ('configure', 'config.make.in', 'config.h.in', 'Makefile.in', 'version.h.in',
                 'nettle.pc.in', 'hogweed.pc.in', 'eccdata.c', 'desdata.c', 'mini-gmp.c', 'mini-gmp.h', 'desdata.stamp',
                 'COPYINGv2', 'COPYINGv3', 'COPYING.LESSERv3', 'README', *NETTLE_HEADERS):
        path = case.source / name
        path.write_bytes(name.encode())
        inputs.append(path)
    for name, template in NETTLE_PC_TEMPLATES.items():
        (case.source / (name + '.pc.in')).write_text(template)
    prefix = case.root / 'gmp'
    case.env['GMP_PREFIX'] = str(prefix)
    for name in ('include/gmp.h', 'lib/libgmp.a'):
        path = prefix / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(name.encode())
        inputs.append(path)
    (prefix / 'include/gmp.h').write_text('#define GMP_LIMB_BITS 64\n#define GMP_NAIL_BITS 0\n'
                                       '#define __GNU_MP_VERSION 6\n#define __GNU_MP_VERSION_MINOR 3\n'
                                       '#define __GNU_MP_VERSION_PATCHLEVEL 0\n')
    return inputs


def relp_inputs(case):
    recording_tools(case, 'CC', 'AR', 'RANLIB', 'BUILD_SHELL', 'MAKE')
    case.env.update(FIXTURE_BUILDER='librelp', FIXTURE_BUILD_FILES='src/.libs/librelp.a',
                    HOST_TRIPLE='fixture-unknown-aether', CFLAGS='-O2', CPPFLAGS='', LDFLAGS='',
                    PKG_CONFIG_PATH='/ambient', GNUTLS_LIBS='-lhost', OPENSSL_LIBS='-lhost')
    for name in ('configure', 'Makefile.in', 'config.h.in', 'src/Makefile.in', 'src/relp.c',
                 'src/tcp.c', 'src/gnutls_fingerprint.c', 'src/gnutls_fingerprint.h',
                 'src/librelp.h', 'COPYING', 'COPYING.ASL20', 'LICENSES/Apache-2.0.txt', 'README'):
        path = case.source / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(name.encode())
    inputs = []
    for provider, names in [('gnutls', ['include/gnutls/gnutls.h', 'include/gnutls/x509.h', 'lib/libgnutls.a']),
                            ('openssl', ['include/openssl/ssl.h', 'include/openssl/x509v3.h',
                                         'include/openssl/err.h', 'include/openssl/opensslv.h',
                                         'lib/libssl.a', 'lib/libcrypto.a'])]:
        prefix = case.root / provider
        case.env[provider.upper() + '_PREFIX'] = str(prefix)
        for name in names:
            path = prefix / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(name.encode())
            inputs.append(path)
    (case.root / 'gnutls/include/gnutls/gnutls.h').write_text('#define GNUTLS_VERSION "3.8.14"\n')
    (case.root / 'openssl/include/openssl/opensslv.h').write_text('# define OPENSSL_VERSION_STR "3.5.10"\n')
    return inputs


def gpg_error_inputs(case):
    recording_tools(case, 'CC', 'CC_FOR_BUILD', 'CPP', 'AR', 'RANLIB', 'AWK', 'BUILD_SHELL', 'MAKE')
    case.env.update(FIXTURE_BUILDER='libgpg-error', HOST_TRIPLE='fixture-unknown-aether',
                    FIXTURE_BUILD_FILES='code-to-errno.h code-from-errno.h err-sources-sym.h '
                                        'err-codes-sym.h errnos-sym.h gpg-error.h gpgrt.h',
                    CFLAGS='-O2', CPPFLAGS='', LDFLAGS='', LDFLAGS_FOR_BUILD='')
    for name in ('configure', 'Makefile.in', 'config.h.in', 'src/Makefile.in', 'src/mkheader.c',
                 'src/mkerrcodes.c', 'src/err-sources.h', 'src/err-codes.h', 'src/errnos.in',
                 'src/gpg-error.h.in', 'COPYING', 'COPYING.LIB', 'README'):
        path = case.source / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(name.encode())
    layout = case.source / 'src/syscfg/lock-obj-pub.fixture-unknown-aether.h'
    layout.parent.mkdir()
    lock = 'typedef struct { long _vers; char _priv[24]; } gpgrt_lock_t;\n#define GPGRT_LOCK_INITIALIZER {1,{{0}}}\n'
    layout.write_text('## Synthetic fixture only\n' + lock)
    case.env['FIXTURE_GPG_HEADER'] = '#define GPG_ERROR_VERSION "1.62"\n' + lock
    return layout


def bash_inputs(case):
    recording_tools(case, 'CC_FOR_BUILD', 'AR_FOR_BUILD', 'RANLIB_FOR_BUILD', 'BUILD_SHELL', 'MAKE')
    case.env.update(FIXTURE_BUILDER='bash', FIXTURE_BUILD_FILES='bash',
                    CFLAGS_FOR_BUILD='-O2', CPPFLAGS_FOR_BUILD='', LDFLAGS_FOR_BUILD='')
    for name in ('configure', 'Makefile.in', 'config.h.in', 'builtins/Makefile.in',
                 'shell.c', 'y.tab.c', 'doc/bash.1', 'COPYING'):
        path = case.source / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(name.encode())
    (case.source / 'patchlevel.h').write_text('#define PATCHLEVEL 0\n')


def coreutils_inputs(case):
    recording_tools(case, 'CC', 'AR', 'RANLIB', 'BUILD_SHELL', 'MAKE')
    case.env.update(FIXTURE_BUILDER='coreutils', FIXTURE_BUILD_FILES='src/tail src/sort',
                    CFLAGS='-O2', LDFLAGS='')
    for name in ('configure', 'Makefile.in', 'lib/config.hin', 'src/tail.c', 'src/sort.c',
                 'man/tail.1', 'man/sort.1', 'COPYING'):
        path = case.source / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(name.encode())


def logrotate_inputs(case):
    cc = case.root / 'cc'
    cc.write_bytes(case.tool.read_bytes())
    cc.chmod(0o700)
    case.env.update(FIXTURE_BUILDER='logrotate', FIXTURE_BUILD_FILES='logrotate',
                    CC=str(cc), CFLAGS='-O2', LDFLAGS='', LIBS='-lambient')
    for file in ('configure', 'Makefile.in', 'config.h.in', 'logrotate.8.in',
                 'config.c', 'log.c', 'logrotate.c', 'COPYING', 'logrotate.conf.5'):
        (case.source / file).write_bytes(file.encode())
    files = []
    for name, notices in [('popt', ['COPYING']), ('iconv', ['COPYING', 'COPYING.LIB', 'libcharset-COPYING.LIB'])]:
        prefix = case.root / name
        case.env[name.upper() + '_PREFIX'] = str(prefix)
        license_dir = 'share/licenses/' + ('libiconv' if name == 'iconv' else 'popt')
        for rel in ['include/' + name + '.h', 'lib/lib' + name + '.a',
                    *(license_dir + '/' + notice for notice in notices)]:
            path = prefix / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(rel.encode())
            files.append(path)
    return files


def terminal_dependency_inputs(case):
    name = case.package
    tool = case.root / 'bound-tool'
    tool.write_bytes(case.tool.read_bytes())
    tool.chmod(0o700)
    case.env.update(FIXTURE_BUILDER=name, CC=str(tool), AR=str(tool), RANLIB=str(tool), AWK=str(tool), NROFF=str(tool), YACC=str(tool), SED=str(tool), PKG_CONFIG=str(tool))
    files = ['configure', 'COPYING']
    if name == 'tmux':
        files += ['tmux.1', 'cmd-parse.y', 'cmd-parse.c']
        prefix = case.root / 'event'
        for file in ('include/event2/event.h', 'include/event2/event-config.h', 'lib/libevent.a', 'share/licenses/libevent/license.txt'):
            path = prefix / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(file.encode())
        case.env['EVENT_PREFIX'] = str(prefix)
    else:
        files += ['src/histedit.h', 'src/makelist', 'src/vi.c', 'src/emacs.c', 'src/common.c', 'doc/editline.3.roff', 'doc/editline.7.roff', 'doc/editrc.5.roff']
    prefix = case.root / 'tinfo'
    for file in ('include/term.h', 'include/curses.h', 'include/termcap.h', 'lib/libtinfo.a', 'share/licenses/ncurses/copying.txt'):
        path = prefix / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())
    case.env['TINFO_PREFIX'] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b'manual @SYSCONFDIR@\n' if file == 'tmux.1' else file.encode())


def file_admin_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool), SED=str(case.tool))
    files = ['configure', *FILE_NOTICES, *['include/' + p for p in FILE_HEADERS[name]]]
    files += ['man/man1/' + c + '.1' for c in FILE_COMMANDS[name]]
    if name == 'attr':
        files.append('xattr.conf')
    else:
        prefix = case.root / 'target-attr'
        (prefix / 'include/attr').mkdir(parents=True)
        (prefix / 'include/attr/error_context.h').write_bytes(b'target attr header')
        case.env['ATTR_PREFIX'] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(('EXPORT int synthetic;\n' if file.startswith('include/') else file).encode())


def log_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool))
    files = ['COPYING', 'README', *LOG_HEADERS[name]]
    if name == 'libestr':
        files += ['configure']
        (case.source / 'src').mkdir()
    else:
        files += [*LOG_BOOTSTRAP, 'README.md']
        (case.source / 'm4').mkdir()
        case.env['AUTORECONF'] = str(case.tool)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def bsd_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool), SED=str(case.tool))
    files = ['configure', 'COPYING', 'README']
    files += MD_HEADERS + MD_HELPERS if name == 'libmd' else ['include/' + p for p in BSD_HEADERS]
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())
    if name == 'libbsd':
        (case.source / 'src').mkdir()
        (case.source / 'include/bsd/sys/cdefs.h').write_bytes(BSD_CDEFS)
        prefix = case.root / 'md'
        (prefix / 'include').mkdir(parents=True)
        (prefix / 'lib').mkdir()
        for header in ('md5.h', 'sha2.h'):
            (prefix / 'include' / header).write_bytes(b'target md header')
        (prefix / 'lib/libmd.a').write_bytes(b'target md archive')
        case.env['LIBMD_PREFIX'] = str(prefix)


def cli_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool))
    for file in ['configure', CLI_HEADERS[name], CLI_READMES[name], 'COPYING']:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())
    if name == 'libpipeline':
        (case.source / 'gl/lib').mkdir(parents=True)
    else:
        prefix = case.root / 'iconv'
        (prefix / 'include').mkdir(parents=True)
        (prefix / 'lib').mkdir()
        (prefix / 'include/iconv.h').write_bytes(b'target iconv header')
        (prefix / 'lib/libiconv.a').write_bytes(b'target iconv archive')
        case.env['ICONV_PREFIX'] = str(prefix)


def web_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool))
    files = ['configure', *WEB_NOTICES[name]]
    if name == 'libpsl':
        files += ['README.md', 'include/libpsl.h.in', 'include/libpsl.h', *PSL_DATA]
        dependencies = [('IDN2_PREFIX', 'libidn2.a', ['idn2.h']),
                        ('UNISTRING_PREFIX', 'libunistring.a', ['unistr.h', 'uniconv.h', 'unicase.h', 'unitypes.h']),
                        ('ICONV_PREFIX', 'libiconv.a', ['iconv.h'])]
    else:
        files += ['README.md', 'libxslt/xsltconfig.h.in', *XSLT_HEADERS]
        dependencies = [('LIBXML2_PREFIX', 'libxml2.a', ['libxml2/libxml/parser.h', 'libxml2/libxml/tree.h', 'libxml2/libxml/xmlversion.h'])]
    for variable, archive, headers in dependencies:
        prefix = case.root / variable.lower()
        (prefix / 'include').mkdir(parents=True)
        (prefix / 'lib').mkdir()
        (prefix / 'lib' / archive).write_bytes(b'target archive')
        for header in headers:
            path = prefix / 'include' / header
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b'target header')
        case.env[variable] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def idn_inputs(case):
    case.env.update(FIXTURE_BUILDER='libidn2', CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool))
    (case.source / 'gl').mkdir()
    (case.source / 'unistring').mkdir()
    files = ['configure', 'README', 'lib/idn2.h.in', 'lib/idn2.h', *IDN_TABLES, *IDN_DATA, *IDN_NOTICES]
    for variable, archive, headers in [('ICONV_PREFIX', 'libiconv.a', ['iconv.h']),
                                     ('UNISTRING_PREFIX', 'libunistring.a', ['unitypes.h', 'unistr.h', 'uniconv.h', 'unictype.h', 'uninorm.h'])]:
        prefix = case.root / variable.lower()
        (prefix / 'include').mkdir(parents=True)
        (prefix / 'lib').mkdir()
        (prefix / 'lib' / archive).write_bytes(b'target archive')
        for header in headers:
            (prefix / 'include' / header).write_bytes(b'target header')
        case.env[variable] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def unicode_library_inputs(case):
    name = case.package
    generated = ['lib/.libs/' + UNICODE_ARCHIVES[name]]
    if name == 'libunistring':
        generated += UNICODE_TOP_HEADERS + UNICODE_SUB_HEADERS[:3]
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool),
                    FIXTURE_BUILD_FILES=' '.join(generated))
    files = ['configure', 'README', *UNICODE_NOTICES[name]]
    if name == 'libunistring':
        files += UNICODE_SOURCE_HEADERS
        prefix = case.root / 'target iconv'
        (prefix / 'include').mkdir(parents=True)
        (prefix / 'lib').mkdir()
        (prefix / 'include/iconv.h').write_bytes(b'target header')
        (prefix / 'lib/libiconv.a').write_bytes(b'target archive')
        case.env['ICONV_PREFIX'] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def arithmetic_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool),
                    CC_FOR_BUILD=str(case.tool), CPP_FOR_BUILD=str(case.tool),
                    FIXTURE_BUILD_FILES='.libs/libgmp.a' if name == 'gmp' else
                    'src/get_patches.c src/.libs/libmpfr.a' if name == 'mpfr' else 'src/.libs/libmpc.a')
    files = ['configure', 'README', *ARITHMETIC_NOTICES[name]]
    if name != 'gmp':
        files += ARITHMETIC_HEADERS[name] if name == 'mpfr' else ['src/mpc.h.in', 'src/mpc-impl.h.in', 'src/mpc.h', 'src/mpc-impl.h']
        for dependency, header, archive in [('GMP_PREFIX', 'gmp.h', 'libgmp.a'), ('MPFR_PREFIX', 'mpfr.h', 'libmpfr.a')]:
            if dependency == 'MPFR_PREFIX' and name != 'libmpc':
                continue
            prefix = case.root / dependency.lower()
            (prefix / 'include').mkdir(parents=True)
            (prefix / 'lib').mkdir()
            (prefix / 'include' / header).write_bytes(b'target header')
            (prefix / 'lib' / archive).write_bytes(b'target archive')
            case.env[dependency] = str(prefix)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def python_library_inputs(case):
    name = case.package
    case.env.update(FIXTURE_BUILDER=name, CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool),
                    CXXFLAGS='', FIXTURE_BUILD_FILES='.libs/libffi.a' if name == 'libffi' else 'libmpdec/libmpdec.a')
    files = ['configure', 'README.md', 'LICENSE'] if name == 'libffi' else [
        'configure', 'README.txt', 'COPYRIGHT.txt', 'libmpdec/mpdecimal.h.in']
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def dev_inputs(case):
    name = case.package
    if name == 'sqlite':
        case.env.update(CC=str(case.tool), AR=str(case.tool), FIXTURE_SQLITE='1')
        files = ['sqlite3.c', 'sqlite3.h', 'sqlite3ext.h', 'README.txt']
    else:
        toolchain = case.root / 'target toolchain.cmake'
        toolchain.write_bytes(b'fixture')
        case.env.update(CMAKE=str(case.tool), CMAKE_TOOLCHAIN_FILE=str(toolchain),
                        FIXTURE_LIBRARY=name, FIXTURE_ARCHIVE=DEV_ARCHIVES[name],
                        FIXTURE_DEV_GENERATED=' '.join(DEV_GENERATED[name]))
        if name in EVENT_HEADERS:
            files = ['CMakeLists.txt', 'README.md', 'LICENSE', *EVENT_HEADERS[name]]
            if name == 'libevent':
                files += ['event-config.h.cmake']
            else:
                files += ['configure.ac', 'LICENSE-extra', 'LICENSE-docs']
                (case.source / 'src').mkdir()
                (case.source / 'src/inet.c').write_bytes(INET_NOTICE + b'int fixture;\n')
        elif name == 'pcre2':
            files = ['CMakeLists.txt', 'configure.ac', 'src/pcre2.h.in',
                     'src/pcre2_chartables.c.dist', 'COPYING', 'LICENCE.md', 'README']
        else:
            files = ['CMakeLists.txt', 'VERSION', 'config.h.cmake.in',
                     'include/libxml/xmlversion.h.in', 'Copyright', 'README.md', *XML_HEADERS]
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())
    if name == 'libxml2':
        for stem in ('dict', 'list'):
            (case.source / (stem + '.c')).write_text('/*\n * Copyright fixture ' + stem + '\n * Permission to use fixture\n */\nint fixture;\n')


def http_inputs(case):
    name = case.package
    toolchain = case.root / 'target toolchain.cmake'
    toolchain.write_bytes(b'fixture')
    case.env.update(CMAKE=str(case.tool), CMAKE_TOOLCHAIN_FILE=str(toolchain),
                    FIXTURE_LIBRARY=name, FIXTURE_HTTP_ARCHIVES=' '.join(HTTP_ARCHIVES[name]))
    if name in HTTP_VERSION:
        case.env['FIXTURE_HTTP_VERSION'] = HTTP_VERSION[name]
    files = ['CMakeLists.txt', 'LICENSE' if name == 'brotli' else 'COPYING',
             'README.md' if name == 'brotli' else 'README.rst', *HTTP_HEADERS[name]]
    if name in HTTP_VERSION:
        files += ['CMakeOptions.txt', 'lib/includes/' + HTTP_VERSION[name] + '.in']
    if name == 'nghttp3':
        files += ['lib/sfparse/COPYING']
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())

    if name == 'nghttp2':
        (case.source / 'lib/sfparse.c').write_text('/*\n * Copyright (c) 2023 sfparse contributors\n */\nint fixture;\n')
    if name == 'ngtcp2':
        # The release also ships a version header. Use only the generated one.
        (case.source / 'lib/includes/ngtcp2/version.h').write_bytes(b'shipped version decoy')


def terminal_inputs(case):
    name = case.package
    hostcc = case.root / 'hostcc'
    hostcc.write_bytes(case.tool.read_bytes())
    hostcc.chmod(0o700)
    case.env.update(FIXTURE_BUILDER=name, CC_FOR_BUILD=str(hostcc))
    files = ['configure']
    if name == 'zsh':
        files += ['LICENCE', 'Doc/zsh.1']
        for folder in ('Src', 'Config'):
            (case.source / folder).mkdir()
        case.env['FIXTURE_BUILD_FILES'] = 'Src/zsh'
        prefix = case.root / 'tinfo'
        for file in ('include/term.h', 'lib/libtinfo.a', 'share/licenses/ncurses/copying.txt'):
            path = prefix / file
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(file.encode())
        case.env['TINFO_PREFIX'] = str(prefix)
    elif name == 'mawk':
        files += ['COPYING', 'man/mawk.1', 'parse.c', 'parse.h']
        case.env['FIXTURE_BUILD_FILES'] = 'mawk'
    else:
        files += ['COPYING', 'misc/terminfo.src', 'INSTALL']
        for folder in ('ncurses', 'include', 'lib'):
            (case.source / folder).mkdir()
        case.env.update(FIXTURE_BUILD_FILES='lib/libtinfo.a', TIC=str(hostcc), FIXTURE_TIC='1',
                        HOSTCC=str(hostcc), BUILD_CPP=str(hostcc), BUILD_CFLAGS='-Og',
                        BUILD_CPPFLAGS='-Ibuild only', BUILD_LDFLAGS='', BUILD_LIBS='')
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def shell_inputs(case):
    name = case.package
    files = ['COPYING', 'AUTHORS']
    if name == 'oniguruma':
        toolchain = case.root / 'toolchain'
        toolchain.write_bytes(b'fixture')
        case.env.update(CMAKE=str(case.tool), CMAKE_TOOLCHAIN_FILE=str(toolchain),
                        FIXTURE_LIBRARY=name, FIXTURE_ARCHIVE='libonig.a')
        files += ['CMakeLists.txt', 'src/oniguruma.h', 'src/oniggnu.h', 'README.md']
    else:
        files.append('configure')
        case.env.update(FIXTURE_BUILDER=name, FIXTURE_BUILD_FILES=name)
        if name == 'time':
            files += ['src/time.c', 'doc/time.info']
            case.env['FIXTURE_BUILD_FILES'] = 'src/time'
        elif name == 'which':
            case.env.update(CXX=str(case.tool), CXXFLAGS='-O2')
            files.append('which.1')
        else:
            prefix = case.root / 'onig'
            for file in ('include/oniguruma.h', 'lib/libonig.a', 'share/licenses/oniguruma/copying.txt',
                         'share/licenses/oniguruma/authors.txt'):
                path = prefix / file
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(file.encode())
            case.env.update(ONIG_PREFIX=str(prefix), YACC=str(case.tool),
                            FIXTURE_BUILD_FILES='jq .libs/libjq.a')
            files += ['jq.1', 'scripts/version', 'src/lexer.c', 'src/lexer.h', 'src/parser.c',
                      'src/parser.h', 'src/builtin.jq', 'src/version.h']
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())


def text_tool_inputs(case):
    name = case.package
    outputs = TEXT_OUTPUTS[name]
    targets = {path.split('/')[0]: [path] for path in outputs}
    if name == 'tree':
        case.env['CC'] = str(case.tool)
        files = TREE_UNITS + ['tree.h']
    else:
        files = ['configure', 'Makefile']
    if name == 'grep':
        targets['grep.1'] = ['doc/grep.1']
        files.append('doc/grep.in.1')
    if name == 'gawk':
        files.append('missing_d/COPYING.LIB')
    for folder in {'grep': ['lib', 'src'], 'findutils': ['gl/lib', 'lib', 'find', 'xargs'],
                   'gawk': ['support']}.get(name, []):
        (case.source / folder).mkdir(parents=True)
    for file in files:
        path = case.source / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(file.encode())
    case.env['FIXTURE_TEXT'] = json.dumps(targets)
    return outputs


def source_tool_inputs(case):
    folder = 'sed' if case.package == 'sed' else 'src'
    (case.source / folder).mkdir()
    (case.source / 'lib').mkdir()
    for path in ('configure', 'Makefile'):
        (case.source / path).write_bytes(b'fixture')
    outputs = [folder + '/' + cmd for cmd in SOURCE_COMMANDS[case.package]]
    case.env['FIXTURE_COMMANDS'] = ' '.join(outputs)
    return outputs


def compression_inputs(case):
    case.env.update(CC=str(case.tool), AR=str(case.tool), RANLIB=str(case.tool),
                    FIXTURE_COMPRESSION='1')
    if case.package == 'bzip2':
        names = BZIP2_UNITS + ['bzip2recover.c']
    elif case.package == 'zstd':
        names = ZSTD_UNITS
    else:
        names = ['configure', 'Makefile']
        (case.source / ('src/xz' if case.package == 'xz' else 'lib')).mkdir(parents=True)
    for name in names:
        path = case.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b'fixture')


def cli_inputs(case, enabled):
    """Mirror the pinned CLI translation units with inert test files."""
    if case.package == 'lz4':
        sources = ['lib/' + f + '.c' for f in
                   ('lz4', 'lz4file', 'lz4frame', 'lz4hc', 'xxhash')]
        sources += ['programs/' + f + '.c' for f in
                    ('bench', 'lorem', 'lz4cli', 'lz4io', 'threadpool', 'timefn', 'util')]
        switches = ['-Ilib', '-DXXH_NAMESPACE=LZ4_',
                    '-DLZ4IO_MULTITHREAD=' + str(int(enabled)),
                    '-DLZ4F_MULTITHREAD=' + str(int(enabled))]
        if enabled:
            switches.append('-pthread')
    else:
        sources = ['xxhash.c'] + ['cli/' + f + '.c' for f in
                  ('xsum_arch', 'xsum_bench', 'xsum_os_specific', 'xsum_output',
                   'xsum_sanity_check', 'xxhsum')]
        switches = []
        if enabled:
            sources.append('xxh_x86dispatch.c')
            switches.append('-DXXHSUM_DISPATCH=1')
    for name in sources:
        path = case.source / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(b'fixture')
    return sources + switches


class PackageDraftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for tool in ('sh', 'cp', 'chmod', 'mkdir', 'awk', 'mv', 'grep', 'cut', 'sed'):
            if shutil.which(tool) is None:
                raise RuntimeError('Required host tool missing: ' + tool)

    def test_recipe_discovery_limit(self):
        from check import discover_recipes

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaisesRegex(ValueError, 'missing draft recipe set'):
                discover_recipes(root)
            paths = []
            for count in range(1, 130):
                path = root / 'packages' / 'base' / str(count) / '1' / 'phases.sh.in'
                path.parent.mkdir(parents=True)
                path.touch()
                paths.append(path)
                if count in (64, 65, 128):
                    self.assertEqual(discover_recipes(root), sorted(paths))
            with self.assertRaisesRegex(ValueError, 'oversized draft recipe set'):
                discover_recipes(root)

    def test_extract_and_target_test_remain_blocked(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for phase in ('extract', 'test'):
                    result = case.run(phase)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b'')
                    self.assertIn(b'BLOCKED:', result.stderr)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_bad_phase_and_arity_have_no_tool_effect(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for args in ((), ('unknown',), ('build', 'extra')):
                    self.assertEqual(case.run(*args).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_work_root_must_be_absolute_nonroot(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for path in ('relative', '/'):
                    result = case.run('build', changes={'WRKDIR': path})
                    self.assertEqual(result.returncode, 64)
                self.assertEqual(case.events(), [])

    def test_make_bootstrap_without_target_make(self):
        with fixture('make') as case:
            for phase in ('patch', 'configure', 'build'):
                result = case.run(phase, omit=('MAKE',),
                                  changes={'OUTDIR': '/outside', 'CONFIG_SITE': 'ambient'})
                self.assertEqual(result.returncode, 0, result.stderr)
            configure, build = case.events()
            self.assertEqual(configure['argv'], [
                './configure', '--prefix=/usr', '--build=build-fixture',
                '--host=target-fixture', '--disable-nls', '--without-guile',
                '--disable-load', '--disable-dependency-tracking'])
            self.assertEqual(build['argv'], ['./build.sh'])
            self.assertEqual(configure['environment']['CXX'], 'false')
            patch = case.recipe / 'files/grep-status.patch'
            self.assertFalse(patch.is_symlink())
            self.assertEqual(hashlib.sha256(patch.read_bytes()).hexdigest(),
                             'f3f07bed39b032edbfd1fc1ae2565ce58081f2a07e364ebeff0cd9bcd5981588')
            for event in (configure, build):
                self.assertEqual(event['cwd'], str(case.source))
                self.assertIsNone(event['environment']['OUTDIR'])
                self.assertEqual(event['environment']['CONFIG_SITE'], '/dev/null')
                for key in ('CC', 'AR', 'RANLIB', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS'):
                    self.assertEqual(event['environment'][key], case.env[key])

    def test_make_requires_toolchain(self):
        with fixture('make') as case:
            for key in ('CC', 'CXX', 'AR', 'RANLIB', 'BUILD_SHELL', 'BUILD_TRIPLE',
                        'HOST_TRIPLE', 'CFLAGS', 'CPPFLAGS', 'LDFLAGS'):
                self.assertNotEqual(case.run('configure', omit=(key,)).returncode, 0)
            self.assertEqual(case.events(), [])

    def test_make_stage_payload(self):
        for docs in (None, 'yes', 'no'):
            with self.subTest(docs=docs), fixture('make') as case:
                (case.source / 'make').write_bytes(b'fixture')
                (case.source / 'COPYING').chmod(0o600)
                if docs != 'no':
                    (case.source / 'doc').mkdir()
                    (case.source / 'doc/make.1').write_text('manual')
                    (case.source / 'doc/make.1').chmod(0o600)
                options = {} if docs is None else {'ORIGINS_DOCS': docs}
                case.stage.mkdir(parents=True)
                result = case.run('stage-install', changes=options)
                self.assertEqual(result.returncode, 0, result.stderr)
                binary = case.stage / 'usr/bin/make'
                self.assertEqual(binary.read_bytes(), b'fixture')
                self.assertEqual(binary.stat().st_mode & 0o777, 0o755)
                share = case.stage / 'usr/share'
                self.assertEqual((share / 'licenses/make/copying.txt').read_bytes(),
                                 (case.source / 'COPYING').read_bytes())
                self.assertEqual((share / 'licenses/make/copying.txt').stat().st_mode & 0o777, 0o644)
                manual = share / 'man/man1/make.1'
                if docs == 'no':
                    self.assertFalse(manual.exists())
                else:
                    self.assertEqual(manual.read_text(), 'manual')
                    self.assertEqual(manual.stat().st_mode & 0o777, 0o644)
                binary.write_bytes(b'keep')
                self.assertNotEqual(case.run('stage-install', changes=options).returncode, 0)
                self.assertEqual(binary.read_bytes(), b'keep')
                self.assertEqual(case.events(), [])

    def test_make_stage_rejects_bad_inputs(self):
        with fixture('make') as case:
            artifact = case.source / 'make'
            artifact.write_bytes(b'fixture')
            self.assertEqual(case.run('stage-install',
                                      changes={'ORIGINS_DOCS': 'maybe'}).returncode, 64)
            self.assertNotEqual(case.run('stage-install').returncode, 0)
            artifact.unlink()
            artifact.symlink_to(case.source / 'COPYING')
            self.assertNotEqual(case.run('stage-install',
                                         changes={'ORIGINS_DOCS': 'no'}).returncode, 0)
            self.assertFalse(case.stage.exists())
            self.assertEqual(case.events(), [])

    def test_dash_configure_keeps_arguments_and_generator_environment(self):
        with fixture('dash') as case:
            canary = case.root / 'not-created'
            flags = 'literal $(touch ' + shlex.quote(str(canary)) + ') and *'
            result = case.run('configure', changes={'CFLAGS': flags})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], [
                './configure', '--prefix=/usr', '--build=build-fixture',
                '--host=target-fixture', '--without-libedit',
                '--enable-lineno', '--disable-fnmatch', '--disable-glob',
                '--disable-tee', '--disable-memfd-create'])
            self.assertEqual(event['environment']['CFLAGS'], flags)
            self.assertEqual(event['environment']['CC_FOR_BUILD'],
                             '/uninvoked/generator-cc')
            self.assertEqual(event['environment']['CPPFLAGS_FOR_BUILD'],
                             '-Igenerator only')
            self.assertEqual(event['cwd'], str(case.source))
            self.assertFalse(canary.exists())

    def test_dash_docs_choice_keeps_notices(self):
        for choice, targets in ((None, ['install-exec', 'install-data']),
                                ('no', ['install-exec'])):
            with self.subTest(choice=choice), fixture('dash') as case:
                changes = {} if choice is None else {'ORIGINS_DOCS': choice}
                result = case.run('stage-install', changes=changes)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual([e['argv'][-1] for e in case.events()],
                                 targets)
                for event in case.events():
                    self.assertIn('DESTDIR=' + str(case.stage), event['argv'])
                notices = case.stage / 'usr/share/licenses/dash'
                self.assertEqual((notices / 'copying.txt').read_bytes(),
                                 b'synthetic dash notice\n')
                self.assertEqual((notices / 'gpl-2.0.txt').read_bytes(),
                                 b'synthetic GPL notice\n')

    def test_bad_docs_choice_rejects_before_stage(self):
        with fixture('dash') as case:
            result = case.run('stage-install', changes={'ORIGINS_DOCS': 'maybe'})
            self.assertEqual(result.returncode, 64)
            self.assertEqual(case.events(), [])
            self.assertFalse(case.stage.exists())

    def test_stage_root_and_destination_checks_precede_effects(self):
        for package in PACKAGES:
            with self.subTest(package=package), fixture(package) as case:
                for changes in ({'ROOT': '/'}, {'ROOT': 'relative'},
                                {'STAGEDIR': str(case.root / 'other')}):
                    self.assertEqual(case.run('stage-install',
                                              changes=changes).returncode, 64)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())
                self.assertFalse((case.root / 'other').exists())

    def test_toybox_configure_uses_explicit_config_and_clears_prefix(self):
        with fixture('toybox') as case:
            result = case.run('configure',
                              changes={'CROSS_COMPILE': 'unexpected-'})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], ['scripts/genconfig.sh', '-n'])
            self.assertEqual(event['environment']['KCONFIG_CONFIG'], '.config')
            self.assertEqual(event['environment']['KCONFIG_ALLCONFIG'],
                             str(case.material / 'miniconfig'))
            self.assertEqual(event['environment']['CROSS_COMPILE'], '')
            self.assertEqual(event['environment']['HOSTCC'],
                             '/uninvoked/host-cc')

    def test_toybox_parallel_budget_and_unstripped_intent(self):
        for budget in ('1', '256'):
            with self.subTest(budget=budget), fixture('toybox') as case:
                result = case.run('build', changes={'CPUS': budget,
                                                   'CROSS_COMPILE': 'wrong-'})
                self.assertEqual(result.returncode, 0, result.stderr)
                event, = case.events()
                self.assertEqual(event['argv'], ['scripts/make.sh'])
                self.assertEqual(event['environment']['CPUS'], budget)
                self.assertEqual(event['environment']['CROSS_COMPILE'], '')
                self.assertEqual(event['environment']['NOSTRIP'], '1')
                self.assertEqual(event['environment']['VERSION'], '0.8.14')
        for budget in ('0', '257', '-1', '010', '999999999999999999999',
                       '2; touch unwanted'):
            with self.subTest(budget=budget), fixture('toybox') as case:
                self.assertEqual(case.run('build',
                                          changes={'CPUS': budget}).returncode,
                                 64)
                self.assertEqual(case.events(), [])
                self.assertFalse((case.source / 'unwanted').exists())

    def test_toybox_stage_has_exact_regular_payload_and_notices(self):
        with fixture('toybox') as case:
            result = case.run('stage-install')
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = case.stage / 'usr/bin/toybox'
            self.assertEqual(payload.read_bytes(), b'synthetic artifact\x00\xff')
            self.assertEqual(payload.stat().st_mode & 0o777, 0o555)
            self.assertEqual(sorted(p.name for p in payload.parent.iterdir()),
                             ['toybox'])
            notices = case.stage / 'usr/share/licenses/toybox'
            self.assertEqual((notices / 'license.txt').read_bytes(),
                             b'synthetic toybox notice\n')
            self.assertEqual((notices / 'gpl-2.0.txt').read_bytes(),
                             b'synthetic GPL notice\n')
            self.assertFalse(any(p.is_symlink() for p in case.stage.rglob('*')))
            self.assertEqual(case.events(), [])

    def test_dev_patch_is_opt_in(self):
        with fixture('toybox-dev') as case:
            patch = case.recipe / 'files/line-read.patch'
            self.assertTrue(patch.is_file() and not patch.is_symlink())
            reviewed = ROOT / 'docs/evidence/dev-stage/review/compare.json'
            self.assertEqual(hashlib.sha256(patch.read_bytes()).hexdigest(),
                             json.loads(reviewed.read_bytes())['patch'])
            shutil.copyfile(patch, case.material / 'files/line-read.patch')
            originals = {}
            for name in ('lib/lib.c', 'toys/posix/grep.c'):
                path = case.source / name
                path.parent.mkdir(parents=True)
                originals[path] = b'synthetic vanilla input\n'
                path.write_bytes(originals[path])
            result = case.run('patch')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(case.events(), [])
            for path, content in originals.items():
                self.assertEqual(path.read_bytes(), content)

    def test_dev_only_grep_and_cut(self):
        with fixture('toybox-dev') as case:
            base = ROOT / 'packages/base/toybox/0.8.14'
            self.assertEqual((case.recipe / 'source.kv').read_bytes(),
                             (base / 'source.kv').read_bytes())
            self.assertEqual((case.recipe / 'files/gpl-2.0.txt').read_bytes(),
                             (base / 'files/gpl-2.0.txt').read_bytes())
            metadata = (case.recipe / 'package.mk.in').read_text().splitlines()
            self.assertIn('PKGNAME := toybox-dev', metadata)
            self.assertIn('DISTNAME := toybox-0.8.14.tar.gz', metadata)
            self.assertEqual((case.recipe / 'miniconfig').read_text(), DEV_INPUT)
            result = case.run('configure', changes={'RAW_CONFIG': DEV_CONFIG,
                                                     'CROSS_COMPILE': 'host-'})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], ['scripts/genconfig.sh', '-n'])
            self.assertEqual(event['environment']['KCONFIG_ALLCONFIG'],
                             str(case.material / 'miniconfig'))
            self.assertEqual(event['environment']['CROSS_COMPILE'], '')
            self.assertEqual(event['environment']['KCONFIG_CONFIG'], '.config')
            self.assertEqual(event['environment']['GENDIR'], 'generated')
            self.assertEqual((case.source / '.config').read_text(), DEV_CONFIG)

    def test_dev_rejects_config_drift(self):
        for invalid in (DEV_CONFIG.replace('CONFIG_GREP=y\n', ''),
                        DEV_CONFIG.replace('CONFIG_CUT=y\n', ''),
                        DEV_CONFIG.replace('# CONFIG_EGREP is not set', 'CONFIG_EGREP=y'),
                        DEV_CONFIG.replace('# CONFIG_FGREP is not set', 'CONFIG_FGREP=y'),
                        DEV_CONFIG.replace('# CONFIG_TOYBOX_SUID is not set',
                                           'CONFIG_TOYBOX_SUID=y'),
                        DEV_CONFIG.replace('UID_SYS=100', 'UID_SYS=0'),
                        DEV_CONFIG + '# CONFIG_TOYBOX_UID_USR is not set\n',
                        DEV_CONFIG + 'CONFIG_SH=y\n', DEV_CONFIG + 'CONFIG_CUT=y\n',
                        DEV_CONFIG + '# CONFIG_GREP is not set\n',
                        DEV_CONFIG + 'CONFIG_TOYBOX_LIBZ=y\n'):
            with self.subTest(invalid=invalid), fixture('toybox-dev') as case:
                result = case.run('configure', changes={'RAW_CONFIG': invalid})
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual((case.source / '.config').read_text(), invalid)
                for phase in ('build', 'stage-install'):
                    self.assertNotEqual(case.run(phase).returncode, 0)
                self.assertEqual(len(case.events()), 1)
                self.assertFalse(case.stage.exists())

    def test_dev_build_and_stage(self):
        with fixture('toybox-dev') as case:
            settings = {'CC': str(case.tool), 'TABLE': DEV_TABLE}
            result = case.run('build', changes=settings)
            self.assertEqual(result.returncode, 0, result.stderr)
            build, cpp = case.events()
            self.assertEqual(build['argv'], ['scripts/make.sh'])
            self.assertEqual(build['environment']['NOSTRIP'], '1')
            self.assertEqual(cpp['argv'], ['-I.', '-E', '-P', '-x', 'c', '-'])
            result = case.run('stage-install', changes=settings)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = case.stage / 'usr/bin'
            self.assertEqual(sorted(p.name for p in payload.iterdir()), ['cut', 'grep'])
            for command in ('cut', 'grep'):
                file = payload / command
                self.assertEqual(file.read_bytes(), (case.source / 'toybox').read_bytes())
                self.assertEqual(file.stat().st_mode & 0o777, 0o555)
                self.assertEqual(file.stat().st_nlink, 1)
            notices = case.stage / 'usr/share/licenses/toybox-dev'
            self.assertEqual((notices / 'license.txt').read_bytes(), b'synthetic toybox notice\n')
            self.assertEqual((notices / 'gpl-2.0.txt').read_bytes(), b'synthetic GPL notice\n')
            self.assertFalse(any(p.is_symlink() for p in case.stage.rglob('*')))
            self.assertNotEqual(case.run('stage-install', changes=settings).returncode, 0)

    def test_dev_dispatch_and_stage_guards(self):
        with fixture('toybox-dev') as case:
            for table in ('', 'APPLET(cut)\nAPPLET(grep)\n', DEV_TABLE + 'APPLET(egrep)\n',
                          DEV_TABLE.replace('cut', 'grep'), DEV_TABLE.replace('grep', 'wc')):
                for phase in ('build', 'stage-install'):
                    result = case.run(phase, changes={'CC': str(case.tool), 'TABLE': table})
                    self.assertNotEqual(result.returncode, 0)
            settings = {'CC': str(case.tool), 'TABLE': DEV_TABLE}
            result = case.run('build', changes=dict(settings, CPP_EXIT='42'))
            self.assertEqual(result.returncode, 42)
            self.assertEqual(case.run('build', changes={'CPUS': '257'}).returncode, 64)
            artifact = case.source / 'toybox'
            artifact.unlink()
            artifact.symlink_to(case.source / 'LICENSE')
            self.assertNotEqual(case.run('stage-install', changes=settings).returncode, 0)
            self.assertFalse(case.stage.exists())

    def test_dev_requires_empty_private_stage_and_notices(self):
        settings = {'TABLE': DEV_TABLE}
        for kind in ('stale', 'symlink', 'missing GPL', 'missing LICENSE'):
            with self.subTest(kind=kind), fixture('toybox-dev') as case:
                settings['CC'] = str(case.tool)
                case.stage.parent.mkdir()
                if kind == 'stale':
                    case.stage.mkdir()
                    (case.stage / '.old').touch()
                elif kind == 'symlink':
                    case.stage.symlink_to(case.source)
                elif kind == 'missing GPL':
                    (case.material / 'files/gpl-2.0.txt').unlink()
                else:
                    (case.source / 'LICENSE').unlink()
                self.assertEqual(case.run('stage-install', changes=settings).returncode, 64)
                self.assertFalse((case.stage / 'usr').exists())

    def test_dev_reference_command_bytes(self):
        # Host reference behavior only. Repeat with staged commands on Aether.
        with fixture('toybox-dev') as case:
            status = case.root / 'config.status'
            manifest = case.root / 'manifest with spaces.tsv'
            missing = case.root / 'missing'
            row = b'S["GENERATE_STDIO_H_FALSE"]=""\n'
            status.write_bytes(row + b'S["GENERATE_STDINT_H_FALSE"]="#"\n')
            manifest.write_bytes(b'a' * 64 + b'\t3\tusr/bin/grep\n' +
                                 b'b' * 64 + b'\t1\tusr/share/a b\n')
            def check(name, args, code, output):
                result = subprocess.run([shutil.which(name, path=os.defpath), *args], cwd=case.root,
                                        env={'LC_ALL': 'C', 'PATH': os.defpath},
                                        capture_output=True, timeout=10)
                self.assertEqual((result.returncode, result.stdout), (code, output))
                self.assertEqual(bool(result.stderr), code > 1 or name == 'cut' and code != 0)
            check('grep', ['GENERATE_STDIO_H_FALSE"]=""', status], 0, row)
            check('grep', ['GENERATE_STDINT_H_FALSE"]=""', status], 1, b'')
            # 4.4.1 actually probes alloca, fnmatch and glob, by pathname.
            disabled = b'S["GL_GENERATE_ALLOCA_H_FALSE"]=""\n'
            status.write_bytes(disabled)
            check('grep', ['GENERATE_ALLOCA_H_FALSE"]=""', status], 0, disabled)
            status.write_bytes(b'S["GL_GENERATE_ALLOCA_H_FALSE"]="#"\n')
            for name in ('ALLOCA', 'FNMATCH', 'GLOB'):
                check('grep', ['GENERATE_' + name + '_H_FALSE"]=""', status], 1, b'')
            template = case.root / 'stdint.in.h'
            template.write_bytes(b'#ifndef @GUARD_PREFIX@_STDINT_H\n'
                                 b'#define GETOPT @GNULIB_UNISTD_H_GETOPT@\n#endif\n')
            check('sed', ['-e', 's|@GUARD_PREFIX@|GL|g', '-e',
                          's/@GNULIB_UNISTD_H_GETOPT@/0/g', template], 0,
                  b'#ifndef GL_STDINT_H\n#define GETOPT 0\n#endif\n')
            check('grep', ['pattern', missing], 2, b'')
            check('cut', ['-f3', manifest], 0, b'usr/bin/grep\nusr/share/a b\n')
            check('cut', ['-f3', missing], 1, b'')

    def test_wc_shares_source_and_pins_owner_selection(self):
        with fixture('wc') as case:
            shared = ROOT / 'packages/base/toybox/0.8.14/source.kv'
            self.assertEqual((case.recipe / 'source.kv').read_bytes(),
                             shared.read_bytes())
            config = (case.recipe / 'miniconfig').read_bytes()
            self.assertEqual(hashlib.sha256(config).hexdigest(),
                             '9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac')

    def test_wc_adjusts_only_generated_dispatcher(self):
        with fixture('wc') as case:
            result = case.run('configure', changes={'RAW_CONFIG': WC_CONFIG,
                                                    'CROSS_COMPILE': 'bad-'})
            self.assertEqual(result.returncode, 0, result.stderr)
            event, = case.events()
            self.assertEqual(event['argv'], ['scripts/genconfig.sh', '-n'])
            self.assertEqual(event['environment']['KCONFIG_ALLCONFIG'],
                             str(case.material / 'miniconfig'))
            self.assertEqual(event['environment']['CROSS_COMPILE'], '')
            self.assertEqual((case.source / '.config').read_text(), STANDALONE)

    def test_wc_rejects_config_drift_and_retains_input(self):
        for text in (STANDALONE, WC_CONFIG + 'CONFIG_TOYBOX=y\n',
                     WC_CONFIG + '# CONFIG_WC is not set\n',
                     WC_CONFIG.replace('CONFIG_WC=y\n', ''),
                     WC_CONFIG.replace('# CONFIG_TOYBOX_SUID is not set',
                                       'CONFIG_TOYBOX_SUID=y'),
                     WC_CONFIG + 'CONFIG_CAT=y\n', WC_CONFIG + 'CONFIG_TOYBOX_LIBZ=y\n'):
            with self.subTest(text=text), fixture('wc') as case:
                result = case.run('configure', changes={'RAW_CONFIG': text})
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual((case.source / '.config').read_text(), text)
                self.assertFalse(case.stage.exists())

    def test_wc_checks_table_then_stops_before_link_or_stage(self):
        with fixture('wc') as case:
            result = case.run('build', changes={'CC': str(case.tool),
                                                'TABLE': '\nAPPLET(wc)\n\n'})
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn(b'BLOCKED: native', result.stderr)
            headers, cpp = case.events()
            self.assertEqual(headers['argv'], ['scripts/make.sh'])
            self.assertEqual(headers['environment']['NOBUILD'], '1')
            self.assertEqual(headers['environment']['GENDIR'], 'generated')
            self.assertEqual(cpp['argv'], ['-I.', '-E', '-P', '-x', 'c', '-'])
            self.assertEqual(case.run('stage-install').returncode, 2)
            self.assertFalse(case.stage.exists())

    def test_wc_rejects_other_tables_and_propagates_compiler_failure(self):
        for table, status in (('', 0), ('APPLET(toybox)\nAPPLET(wc)', 0),
                              ('APPLET(wc)\nAPPLET(wc)', 0), ('APPLET(wc)', 39)):
            with self.subTest(table=table, status=status), fixture('wc') as case:
                result = case.run('build', changes={'CC': str(case.tool),
                                  'TABLE': table, 'CPP_EXIT': str(status)})
                self.assertEqual(result.returncode, status or 1)
                self.assertNotIn(b'BLOCKED: native', result.stderr)
                self.assertFalse(case.stage.exists())

    def test_wc_rechecks_config_before_generation(self):
        with fixture('wc') as case:
            (case.source / '.config').write_text(WC_CONFIG)
            self.assertNotEqual(case.run('build').returncode, 0)
            self.assertEqual(case.events(), [])

    def test_missing_binding_cannot_reach_recording_tool(self):
        for package, omitted in (('dash', 'CC_FOR_BUILD'),
                                 ('wc', 'HOSTCC'),
                                 ('toybox', 'HOSTCC')):
            with self.subTest(package=package), fixture(package) as case:
                result = case.run('configure', omit=(omitted,))
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(case.events(), [])
                self.assertFalse(case.stage.exists())

    def test_tool_failure_is_preserved(self):
        for package in PACKAGES:
            for phase in ('configure', 'build'):
                with self.subTest(package=package, phase=phase):
                    with fixture(package) as case:
                        changes = {'FIXTURE_EXIT': '37'}
                        if package in RUST_SEARCH_TOOLS:
                            rust_search_inputs(case)
                            if phase == 'configure':
                                self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                                self.assertEqual(case.events(), [])
                                continue
                        if package in GO_SHELL_TOOLS:
                            go_shell_inputs(case)
                            if phase == 'configure':
                                self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                                self.assertEqual(case.events(), [])
                                continue
                        if package == 'rhash':
                            rhash_inputs(case)
                            if phase == 'configure':
                                self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                                self.assertEqual(case.events(), [])
                                continue
                        if package in SHELL_SCRIPTS or package in DATA_INPUT_FILES or package in PYTHON_INPUTS:
                            prepare = (python_input_sources if package in PYTHON_INPUTS else
                                       data_input_sources if package in DATA_INPUT_FILES else shell_script_inputs)
                            prepare(case)
                            self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                            self.assertEqual(case.events(), [])
                            self.assertFalse(case.stage.exists())
                            continue
                        if package in BUILD_TOOLS or package in GENERATORS:
                            (builder_inputs if package in BUILD_TOOLS else generator_inputs)(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in ENCODING_LIBS:
                            encoding_lib_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in STATIC_DEV:
                            static_dev_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in CALCULATORS:
                            calculator_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in ('bash', 'nettle', 'librelp', 'libgpg-error', 'logrotate', 'coreutils'):
                            prepare = {'bash': bash_inputs, 'nettle': nettle_inputs, 'librelp': relp_inputs, 'libgpg-error': gpg_error_inputs,
                                       'coreutils': coreutils_inputs,
                                       'logrotate': logrotate_inputs}
                            prepare[package](case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in TERMINAL_DEPS:
                            terminal_dependency_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in FILE_ADMIN:
                            file_admin_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in LOG_LIBS:
                            log_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in BSD_LIBS:
                            bsd_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in CLI_LIBS:
                            cli_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in WEB_LIBS:
                            web_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in IDN_LIBS:
                            idn_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in UNICODE_LIBS:
                            unicode_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in ARITHMETIC_LIBS:
                            arithmetic_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in PYTHON_LIBS:
                            python_library_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in DEV_LIBS:
                            dev_inputs(case)
                            if package == 'sqlite' and phase == 'configure':
                                self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                                self.assertEqual(case.events(), [])
                                continue
                            if phase == 'build' and package != 'sqlite':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in HTTP_LIBS:
                            http_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in TERMINAL_TOOLS:
                            terminal_inputs(case)
                            if phase == 'build':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in ARCHIVES or package in DATA_LIBS or package in SHELL_TOOLS:
                            (shell_inputs if package in SHELL_TOOLS else archive_inputs)(case)
                            if phase == 'build' and package != 'tar':
                                self.assertEqual(case.run('configure').returncode, 0)
                                case.log.unlink()
                        if package in TEXT_TOOLS:
                            text_tool_inputs(case)
                        if package in SOURCE_TOOLS:
                            source_tool_inputs(case)
                        if package in COMPRESSION:
                            compression_inputs(case)
                        if package in ('lz4', 'xxhash', 'bzip2', 'zstd', 'tree'):
                            if phase == 'configure':
                                self.assertEqual(case.run(phase, changes=changes).returncode, 0)
                                self.assertEqual(case.events(), [])
                                continue
                            if package in ('lz4', 'xxhash'):
                                cli_inputs(case, False)
                            changes['CC'] = str(case.tool)
                        result = case.run(phase, changes=changes)
                        self.assertEqual(result.returncode, 37)
                        self.assertEqual(len(case.events()), 1)
                        self.assertFalse(case.stage.exists())

    def test_failed_dash_install_retains_partial_state_and_stops(self):
        with fixture('dash') as case:
            case.stage.mkdir(parents=True)
            partial = case.stage / 'partial'
            sentinel = case.root / 'unrelated'
            sentinel.write_bytes(b'keep')
            result = case.run('stage-install', changes={
                'FIXTURE_EXIT': '37', 'FIXTURE_PARTIAL': str(partial)})
            self.assertEqual(result.returncode, 37)
            event, = case.events()
            self.assertEqual(event['argv'][-1], 'install-exec')
            self.assertEqual(partial.read_bytes(), b'partial')
            self.assertEqual(sentinel.read_bytes(), b'keep')
            self.assertFalse((case.stage / 'usr/share/licenses').exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
