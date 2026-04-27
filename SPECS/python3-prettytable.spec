Name:           python3-prettytable
Version:        3.16.0
Release:        1%{?dist}
Summary:        Library for displaying tabular data in a visually appealing ASCII format
Summary(ru):    Библиотека для отображения табличных данных в виде ASCII-таблиц

License:        BSD-3-Clause
URL:            http://code.google.com/p/prettytable
Source0:        https://files.pythonhosted.org/packages/99/b1/85e18ac92afd08c533603e3393977b6bc1443043115a47bb094f3b98f94f/prettytable-3.16.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-packaging
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-typing-extensions
BuildRequires:  python3-xml

Requires:       python3

%description
PrettyTable is a simple Python library designed to make it quick and easy to
represent tabular data in visually appealing ASCII tables. It was inspired by
the ASCII tables used in the PostgreSQL shell psql. PrettyTable allows for
selection of which columns are to be printed, independent alignment of columns
(left or right justified or centred) and printing of "sub-tables" by specifying
a row range.

%description -l ru
PrettyTable — простая Python-библиотека, позволяющая быстро и удобно представлять
табличные данные в виде читаемых ASCII-таблиц. Вдохновлена форматом таблиц,
используемых в оболочке PostgreSQL psql. Поддерживает выбор выводимых колонок,
независимое выравнивание (влево/вправо/по центру) и печать «подтаблиц» по
диапазону строк.

%prep
%autosetup -p1 -n prettytable-%{version}

# RU: Преобразуем license-files в таблицу, как того требует hatchling.
# EN: Convert license-files into a table as required by hatchling.
sed -i -E 's/^\s*license-files\s*=\s*\[(.*)\]\s*$/[project.license-files]\npaths = [\1]/' pyproject.toml

# RU: Явно прописываем версию, чтобы hatchling не искал её динамически.
# EN: Explicitly set version so hatchling does not attempt dynamic version lookup.
sed -i '/^\[project\]/a version = "%{version}"' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install

%if 0%{?with_check}
%check
LANG=en_US.UTF-8 python3 prettytable_test.py
%endif

%files
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 3.16.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
