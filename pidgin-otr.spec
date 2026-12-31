Summary:	Off-The-Record Messaging plugin for Pidgin
Summary(pl.UTF-8):	Wtyczka komunikacji protokołem Off-The-Record dla Pidgina
Name:		pidgin-otr
Version:	4.0.2
Release:	2
Source0:	https://otr.cypherpunks.ca/%{name}-%{version}.tar.gz
# Source0-md5:	7ef14e1334a4bc80e5d530f9a3cfc626
License:	GPL v2
Group:		Applications/Networking
URL:		https://otr.cypherpunks.ca/
BuildRequires:	gettext-tools
BuildRequires:	glib2-devel >= 1:2.6
BuildRequires:	gtk+2-devel >= 2:2.6
BuildRequires:	intltool
BuildRequires:	libgcrypt-devel >= 1.2.0
BuildRequires:	libgpg-error-devel
BuildRequires:	libotr-devel >= 4.0.0
BuildRequires:	libpurple-devel >= 2.0
BuildRequires:	perl-XML-Parser
BuildRequires:	pidgin-devel >= 2.0.0
BuildRequires:	pkgconfig
Requires:	glib2%{?_isa} >= 1:2.6
Requires:	gtk+2%{?_isa} >= 2:2.6
Requires:	libgcrypt%{?_isa} >= 1.2.0
Requires:	pidgin%{?_isa} >= 2.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is a Pidgin plugin which implements Off-The-Record (OTR)
Messaging. It is known to work (at least) under the Linux and Windows
versions of Pidgin (2.x).

%description -l pl.UTF-8
Ten pakiet zawiera wtyczkę Pidgina z implementacją protokołu
komunikacji OTR (Off-The-Record). Działa (co najmniej) pod Linuksem i
Windows z Pidginem 2.x.

%prep
%setup -q

%build
%configure \
	--disable-silent-rules

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	 DESTDIR=$RPM_BUILD_ROOT

# libtool insists on creating this
%{__rm} $RPM_BUILD_ROOT%{_libdir}/pidgin/pidgin-otr.la

%{__mv} $RPM_BUILD_ROOT%{_datadir}/locale/{my_MM,my}
%{__mv} $RPM_BUILD_ROOT%{_datadir}/locale/{nb_NO,nb}

%find_lang %{name}

%clean
rm -rf $RPM_BUILD_ROOT

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%{_libdir}/pidgin/pidgin-otr.so
