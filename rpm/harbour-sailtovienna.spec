Name:       harbour-sailtovienna
Summary:    Wiener Linien realtime departures
Version:    0.6.0
Release:    1
License:    GPLv3
URL:        https://github.com/kelvan/sailtoVienna
Source0:    %{name}-%{version}.tar.bz2
BuildArch:  noarch

BuildRequires: qt5-qttools-linguist
BuildRequires: desktop-file-utils

Requires:   sailfishsilica-qt5 >= 0.10.9
Requires:   libsailfishapp-launcher
Requires:   pyotherside-qml-plugin-python3-qt5 >= 1.2
Requires:   qt5-qtdeclarative-import-positioning
Requires:   nemo-qml-plugin-configuration-qt5
Requires:   python3-base

%description
Shows realtime departures of Vienna public transport (Wiener Linien)
using the Wiener Linien open data API.

%prep
%setup -q -n %{name}-%{version}

%build
if [ ! -f pyWL/stations.db ]; then
    echo "ERROR: pyWL/stations.db missing - run ./make-stations-db.sh first" >&2
    exit 1
fi
# the QML uses qsTrId(), so translations must be compiled id based
lrelease -idbased translations/silica/*.ts

%install
rm -rf %{buildroot}
D=%{buildroot}%{_datadir}/%{name}
mkdir -p $D/qml $D/glue $D/pyWL $D/data $D/translations
cp -a qml/silica/. $D/qml/
cp -a glue/*.py $D/glue/
mkdir -p $D/pyWL/pywl $D/pyWL/db
cp -a pyWL/config.py pyWL/stations.db $D/pyWL/
cp -a pyWL/pywl/*.py $D/pyWL/pywl/
cp -a pyWL/db/*.py $D/pyWL/db/
cp -a data/cover.png $D/data/
cp -a translations/silica/*.qm $D/translations/
install -D -m 644 data/%{name}.png \
    %{buildroot}%{_datadir}/icons/hicolor/86x86/apps/%{name}.png
install -D -m 644 data/%{name}.desktop \
    %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-install --delete-original \
    --dir %{buildroot}%{_datadir}/applications \
    %{buildroot}%{_datadir}/applications/*.desktop

%files
%defattr(-,root,root,-)
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/86x86/apps/%{name}.png
