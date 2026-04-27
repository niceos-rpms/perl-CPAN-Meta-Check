Name:           perl-CPAN-Meta-Check
Version:        0.018
Release:        1%{?dist}
Summary:        CPAN metadata checker for Perl distributions
Summary(ru):    Проверка метаданных CPAN для дистрибутивов Perl

# RU: SPDX-выражение по данным upstream META (x_spdx_expression).
# EN: SPDX expression according to upstream META (x_spdx_expression).
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/pod/CPAN::Meta::Check
Source0:        https://cpan.metacpan.org/authors/id/L/LE/LEONT/CPAN-Meta-Check-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl
Requires:       perl(:MODULE_COMPAT_%(eval "`perl -V:version`"; echo $version))

%description
CPAN::Meta::Check provides utilities to verify requirements in a CPAN::Meta
object. It helps ensure that metadata and declared prerequisites are consistent
and can be satisfied by the target environment.

%description -l ru
CPAN::Meta::Check предоставляет утилиты для проверки требований, описанных в
объекте CPAN::Meta. Это помогает убедиться, что метаданные и заявленные
зависимости корректны и могут быть удовлетворены целевым окружением.

%prep
%setup -q -n CPAN-Meta-Check-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%make_build test

%install
%{__rm} -rf %{buildroot}

%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.018-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
