Name:		python-catalogus
Version:	0.1.2
Release:	1
Summary:	Name-to-object registry for plugins
License:	GPL-2.0-or-later
Group:		Development/Python
URL:		https://github.com/breezy-team/catalogus
Source0:	https://files.pythonhosted.org/packages/source/c/catalogus/catalogus-%{version}.tar.gz
BuildSystem:	python
BuildArch:	noarch
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(setuptools-scm)
BuildRequires:	python%{pyver}dist(wheel)

%description
Classes that map a name to an object. Breezy uses this as its plugin
registry.

%files
%{py_sitedir}/catalogus
%{py_sitedir}/catalogus-*.*-info
