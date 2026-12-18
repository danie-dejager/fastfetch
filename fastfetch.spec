Name:           fastfetch
Version:        2.73.0
Release:        1%{?dist}
Summary:        Like neofetch, but much faster because written in C

License:        MIT
URL:            https://github.com/fastfetch-cli/fastfetch
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  python3

# Compiler
# Compiler selection
%if 0%{?rhel} == 9
BuildRequires:  clang20
BuildRequires:  clang20-devel
%global clang_ver 20
%endif

%if 0%{?rhel} == 10
BuildRequires:  clang20
BuildRequires:  clang20-devel
%global clang_ver 20
%endif

%if 0%{?amzn} == 2023
BuildRequires:  clang22
BuildRequires:  clang22-devel
BuildRequires:  libdrm-devel
%global clang_ver 22
%endif

# Fallback for other distributions
%{!?clang_ver:%global clang_ver 20}

%global clang_cc  clang-%{clang_ver}
%global clang_cxx clang++-%{clang_ver}

BuildRequires:  pciutils-devel
BuildRequires:  dconf-devel
BuildRequires:  dbus-devel
BuildRequires:  sqlite-devel
BuildRequires:  zlib-devel
BuildRequires:  glib2-devel
BuildRequires:  ocl-icd-devel
BuildRequires:  yyjson-devel > 0.9.0
BuildRequires:  elfutils-libelf-devel
BuildRequires:  rpm-devel

Recommends:     hwdata
Recommends:     dconf
Recommends:     sqlite
Recommends:     zlib
Recommends:     glib2
Recommends:     ddcutil

%global debug_package %{nil}

%if 0%{?amzn} == 2023
%global _lto_cflags %{nil}
%endif

%description
fastfetch is a neofetch-like tool for fetching system information and
displaying it in a pretty way. It is written in C to achieve much better
performance while supporting Linux and Android. It also uses multithreading
and caching to minimize startup time.

%package bash-completion
Summary: Bash completion files for %{name}
Requires: bash-completion
Requires: %{name} = %{version}-%{release}
BuildArch: noarch

%description bash-completion
%{summary}

%package fish-completion
Summary: Fish completion files for %{name}
Requires: fish
Requires: %{name} = %{version}-%{release}
BuildArch: noarch

%description fish-completion
%{summary}

%package zsh-completion
Summary: Zsh completion files for %{name}
Requires: zsh
Requires: %{name} = %{version}-%{release}
BuildArch: noarch

%description zsh-completion
%{summary}

%prep
%autosetup -p1

%build
%cmake \
    -DCMAKE_C_COMPILER=%{clang_cc} \
    -DCMAKE_CXX_COMPILER=%{clang_cxx} \
    -DBUILD_TESTS=ON \
    -DBUILD_FLASHFETCH=OFF

%cmake_build

%check
%ctest --output-on-failure

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/%{name}/
%{_mandir}/man1/fastfetch.1*

%files bash-completion
%{_datadir}/bash-completion/completions/%{name}

%files fish-completion
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%files zsh-completion
%{_datadir}/zsh/site-functions/_%{name}

%changelog
* Fri Dec 18 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.73.0-1
* Mon Nov 30 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.72.0-1
* Wed Nov 25 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.71.0-1
* Wed Oct 14 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.70.0-1
* Sun Sep 27 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.69.0-1
* Tue Sep 02 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.68.1-1
* Tue Sep 01 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.68.0-1
* Thu Aug 06 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.67.0-2
- Build using clang
* Thu Aug 06 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.67.0-1
* Fri Jul 10 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.66.0-1
* Tue Jun 9 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.64.2-1
* Fri Jun 5 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.64.1-1
* Wed Jun 3 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.64.0-1
* Sun May 17 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.63.1-1
* Sun Apr 26 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.62.1-1
* Sat Mar 7 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.61.0-1
* Sat Mar 7 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.60.0-1
* Sun Jan 15 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.59.0-1
* Wed Jan 21 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.58.0-1
* Wed Jan 14 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.57.1-1
* Mon Jan 12 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.57.0-1
* Sun Jan 11 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.56.1-2
* Thu Dec 18 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.56.1-1
* Fri Dec 5 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.56.0-1
* Tue Dec 2 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.55.1-2
* Tue Nov 16 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.55.1-1
* Tue Nov 11 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.55.0-1
* Sun Oct 19 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.54.0-1
* Tue Oct 7 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.53.0-2
* Wed Sep 24 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.53.0-1
* Sat Sep 13 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.52.0-1
* Sat Aug 16 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.50.2-1
* Thu Aug 14 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.50.1-1
* Thu Jul 31 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.49.0-1
* Fri Jul 18 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.48.1-1
* Wed Jul 16 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.48.0-1
* Sun Jul 6 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.47.0-1
* Sun Jun 22 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.46.0-1
* Thu Jun 5 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.45.0-1
* Wed May 27 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.44.0-1
* Wed May 14 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.43.0-2
* Wed May 14 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.43.0-1 
* Wed Apr 30 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.42.0-1 
* Sat Apr 20 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.41.0-1 
* Sat Apr 12 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.40.4-1
* Fri Apr 6 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.40.3-1
* Fri Apr 4 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.40.2-1
* Sun Mar 23 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.39.1-1
* Sat Mar 8 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.38.0-1
* Wed Feb 19 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.37.0-1
* Tue Feb 11 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.36.1-1
* Mon Feb 10 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.36.0-1
* Sun Jan 26 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.35.0-1
* Tue Jan 21 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.34.1-2
* Tue Jan 14 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.34.1-1
* Fri Jan 10 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.34.0-1
* Thu Dec 26 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.33.0-1
* Thu Dec 5 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.31.0-1
* Mon Nov 18 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.30.1-1
- A hotfix release that fixes a build failure when running cmake outside of build directory.
* Mon Nov 18 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.30.0-1
* Mon Nov 1 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.29.0-1
* Thu Oct 24 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.28.0-1
* Mon Sep 30 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.26.1-1
* Wed Sep 11 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.25.0-1
* Wed Sep 11 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.24.0-1
* Tue Sep 3 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.23.0-1
* Tue Aug 27 2024 - Danie de Jager <danie.dejager@gmail.com> - 2.22.0-1
* Wed Aug 14 2024 Danie de Jager <danie.dejager@gmail.com> - 2.21.2-1
* Sun Aug 11 2024 Danie de Jager <danie.dejager@gmail.com> - 2.21.1-1
* Tue Aug 6 2024 Danie de Jager <danie.dejager@gmail.com> - 2.21.0-1
* Fri Jul 26 2024 Danie de Jager <danie.dejager@gmail.com> - 2.20.0-1
* Mon Jul 22 2024 Danie de Jager <danie.dejager@gmail.com> - 2.19.0-1
* Mon Jul 15 2024 Danie de Jager <danie.dejager@gmail.com> - 2.18.1-1
* Thu Jul 4 2024 Danie de Jager <danie.dejager@gmail.com> - 2.17.2-1
* Sat Jun 29 2024 Danie de Jager <danie.dejager@gmail.com> - 2.17.1-1
* Fri Jun 7 2024 Danie de Jager <danie.dejager@gmail.com> - 2.15.0-1
* Fri May 31 2024 Danie de Jager <danie.dejager@gmail.com> - 2.14.0-1
* Thu May 23 2024 Danie de Jager <danie.dejager@gmail.com> - 2.13.2-1
* Tue May 21 2024 Danie de Jager <danie.dejager@gmail.com> - 2.13.1-1
* Mon May 20 2024 Danie de Jager <danie.dejager@gmail.com> - 2.13.0-1
* Tue May 14 2024 Danie de Jager <danie.dejager@gmail.com> - 2.12.0-1
* Mon May 6 2024 Danie de Jager <danie.dejager@gmail.com> - 2.11.4-1
* Mon May 6 2024 Danie de Jager <danie.dejager@gmail.com> - 2.11.3-1
* Fri May 3 2024 Danie de Jager <danie.dejager@gmail.com> - 2.11.2-1
* Thu May 2 2024 Danie de Jager <danie.dejager@gmail.com> - 2.11.1-1
* Thu May 2 2024 Danie de Jager <danie.dejager@gmail.com> - 2.11.0-1
* Tue Apr 23 2024 Danie de Jager <danie.dejager@gmail.com> - 2.10.2-1
* Thu Apr 16 2024 Danie de Jager <danie.dejager@gmail.com> - 2.9.2-1
- add yyjson-devel build depedency.
* Thu Apr 4 2024 Danie de Jager <danie.dejager@gmail.com> - 2.9.0-1
- dropped dependency libpci for hwdata.
* Mon Mar 25 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.10-1
* Fri Mar 15 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.9-1
* Fri Mar 8 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.8-1
* Tue Mar 5 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.7-1
* Tue Feb 27 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.6-1
* Sun Feb 25 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.5-1
* Tue Feb 13 2024 Danie de Jager <danie.dejager@gmail.com> - 2.8.3-1
* Fri Feb 2 2024 Danie de Jager <danie.dejager@gmail.com> - 2.7.1-2
- use UPX to compress binary.
* Fri Feb 2 2024 Danie de Jager <danie.dejager@gmail.com> - 2.7.1-1
- Initial build based on Fedora Spec.
- Removed dependencies
