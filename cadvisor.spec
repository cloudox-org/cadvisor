%global debug_package %{nil}
%global user root
%global group root

Name: cadvisor
Version: 0.61.1
Release: 1%{?dist}
Summary: Container resource usage and performance metrics exporter
License: ASL 2.0
URL:     https://github.com/google/cadvisor

Source0: https://github.com/google/cadvisor/releases/download/v%{version}/%{name}-v%{version}-linux-amd64
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
cAdvisor (Container Advisor) provides container users an understanding of the resource usage and performance characteristics of their running containers.

%prep

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/%{name}
install -D -m 755 %{SOURCE0} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/%{name}
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.61.1-1
- Update to 0.61.1
- Publish RPMs as GitHub release assets instead of copying them over SSH
- 0.61.1: build: Install libipmctl5 from bookworm in the bootstrap image #3965
- 0.61.1: sysinfo: Report L2 caches shared by several cores #3954
- 0.61.1: sysinfo: Count the threads of all cores for the node cache check #3955
- 0.61.1: deps: Bump github.com/opencontainers/cgroups to v0.1.1 #3968
- 0.61.0: build(deps): Bump the go_modules group across 3 directories #3929
- 0.61.0: Exclude monotonic memory counters from StatsEq comparison #3944
- Fix spec typos and normalize summary/changelog
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 0.60.6-1
- Bump version to 0.60.6
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 0.60.5-1
- Initial packaging for the 0.60.5 branch
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.56.2-1
- Initial packaging for the 0.56.2 branch
