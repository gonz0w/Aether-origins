# Research basis

Design comparison from the preceding project discussion, 2026-09-06. These links
are explanatory prior art, not executable dependencies, immutable pins or audits.

- Fedora Dist-Git separates packaging history from source archives:
  https://fedoraproject.org/wiki/Package_Source_Control
- pkgsrc, BSD Ports and Gentoo favor readable recipes and explicit distfile identity:
  https://ftp.pkgsrc.org/pub/pkgsrc/current/pkgsrc/doc/pkgsrc.html
  https://docs.freebsd.org/en/books/porters-handbook/book/
  https://www.openbsd.org/faq/ports/ports.html
  https://devmanual.gentoo.org/general-concepts/manifest/index.html
- Guix authenticates repository updates; Nixpkgs offers composable overlays:
  https://arxiv.org/abs/2206.14606
  https://nixos.org/manual/nixpkgs/unstable/
- Debian preserves upstream/distribution source separation; Alpine uses shell recipes:
  https://www.debian.org/doc/manuals/debian-handbook/sect.source-package-structure.da.html
  https://wiki.alpinelinux.org/wiki/APKBUILD_Reference
- AUR and Homebrew show community workflows; availability does not imply trust:
  https://wiki.archlinux.org/title/Arch_User_Repository
  https://docs.brew.sh/Taps
- Spack mirrors and Cargo source replacement inform retained offline inputs:
  https://spack.readthedocs.io/en/latest/mirrors.html
  https://doc.rust-lang.org/cargo/reference/source-replacement.html
- TUF is the publication protocol evaluation target; in-toto informs evidence:
  https://theupdateframework.github.io/specification/latest/
  https://in-toto.readthedocs.io/en/latest/api.html
- Go's checksum database informs possible future transparency:
  https://go.dev/ref/mod#checksum-database
- IPFS persistence and Software Heritage inform optional distribution/preservation:
  https://docs.ipfs.tech/concepts/persistence/
  https://docs.softwareheritage.org/devel/swh-model/persistent-identifiers.html
- XZ demonstrates why authentic source and build scripts still need scrutiny:
  https://tukaani.org/xz-backdoor/

Recheck exact versions, APIs and licenses during dependency/backend selection.
No source tarballs or third-party executable package recipes are imported here.
