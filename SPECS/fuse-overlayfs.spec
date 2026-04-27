Name:           fuse-overlayfs
Version:        1.15
Release:        1%{?dist}
Summary:        A FUSE implementation of overlayfs
Summary(ru):    Реализация наложения файловых систем для FUSE
License:        GPL-3.0-or-later
URL:            https://github.com/containers/fuse-overlayfs

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        fuse-overlayfs-%{version}.tar.gz

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  fuse-devel
BuildRequires:  make
BuildRequires:  systemd-rpm-macros

Requires:       fuse
Requires:       kmod

%description
fuse-overlayfs is a user-space filesystem that provides overlay-like functionality similar to
kernel overlayfs, without requiring elevated privileges. It allows merging multiple directory trees
into a unified view, which is commonly used for rootless container storage.

%description -l ru
fuse-overlayfs — файловая система в пространстве пользователя, реализующая наложение каталогов
аналогично kernel overlayfs, но без необходимости привилегий суперпользователя. Она позволяет
объединять несколько деревьев каталогов в единое представление и широко используется в контейнерных
сценариях, включая rootless-хранение слоёв.

%prep
%autosetup -p1

%build
./autogen.sh
%configure
make %{?_smp_mflags}

%install
%make_install
install -d %{buildroot}%{_modulesloaddir}
echo fuse > %{buildroot}%{_modulesloaddir}/fuse-overlayfs.conf

%files
%defattr(-,root,root,-)
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man1/*
%config(noreplace) %{_modulesloaddir}/fuse-overlayfs.conf

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.15-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
