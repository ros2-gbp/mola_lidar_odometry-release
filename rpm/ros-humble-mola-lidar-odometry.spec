%bcond_without tests
%bcond_without weak_deps

%global __os_install_post %(echo '%{__os_install_post}' | sed -e 's!/usr/lib[^[:space:]]*/brp-python-bytecompile[[:space:]].*$!!g')
%global __provides_exclude_from ^/opt/ros/humble/.*$
%global __requires_exclude_from ^/opt/ros/humble/.*$

%global __cmake_in_source_build 1

Name:           ros-humble-mola-lidar-odometry
Version:        3.9.0
Release:        1%{?dist}%{?release_suffix}
Summary:        ROS mola_lidar_odometry package

License:        GPLv3
URL:            https://docs.mola-slam.org/
Source0:        %{name}-%{version}.tar.gz

Requires:       cli11-devel
Requires:       ros-humble-mola-bridge-ros2 >= 3.4.1
Requires:       ros-humble-mola-common
Requires:       ros-humble-mola-imu-preintegration >= 3.1.0
Requires:       ros-humble-mola-input-kitti-dataset
Requires:       ros-humble-mola-input-kitti360-dataset
Requires:       ros-humble-mola-input-mulran-dataset
Requires:       ros-humble-mola-input-paris-luco-dataset
Requires:       ros-humble-mola-input-rawlog
Requires:       ros-humble-mola-input-rosbag1
Requires:       ros-humble-mola-input-rosbag2
Requires:       ros-humble-mola-kernel >= 3.4.0
Requires:       ros-humble-mola-launcher
Requires:       ros-humble-mola-metric-maps >= 3.9.0
Requires:       ros-humble-mola-pose-list
Requires:       ros-humble-mola-relocalization >= 3.9.0
Requires:       ros-humble-mola-state-estimation-simple
Requires:       ros-humble-mola-state-estimation-smoother >= 3.1.0
Requires:       ros-humble-mola-viz
Requires:       ros-humble-mola-viz-imgui
Requires:       ros-humble-mola-yaml >= 3.4.0
Requires:       ros-humble-mp2p-icp >= 3.5.0
Requires:       ros-humble-mrpt-maps >= 3.6.0
Requires:       tbb-devel
Requires:       ros-humble-ros-workspace
BuildRequires:  cli11-devel
BuildRequires:  cmake3
BuildRequires:  eigen3-devel
BuildRequires:  ros-humble-ament-cmake
BuildRequires:  ros-humble-ament-cmake-gtest
BuildRequires:  ros-humble-ament-cmake-xmllint
BuildRequires:  ros-humble-mola-common
BuildRequires:  ros-humble-mola-imu-preintegration >= 3.1.0
BuildRequires:  ros-humble-mola-input-kitti-dataset
BuildRequires:  ros-humble-mola-input-kitti360-dataset
BuildRequires:  ros-humble-mola-input-mulran-dataset
BuildRequires:  ros-humble-mola-input-paris-luco-dataset
BuildRequires:  ros-humble-mola-input-rawlog
BuildRequires:  ros-humble-mola-input-rosbag1
BuildRequires:  ros-humble-mola-input-rosbag2
BuildRequires:  ros-humble-mola-kernel >= 3.4.0
BuildRequires:  ros-humble-mola-pose-list
BuildRequires:  ros-humble-mola-relocalization >= 3.9.0
BuildRequires:  ros-humble-mola-state-estimation-simple
BuildRequires:  ros-humble-mola-state-estimation-smoother >= 3.1.0
BuildRequires:  ros-humble-mola-yaml >= 3.4.0
BuildRequires:  ros-humble-mp2p-icp >= 3.5.0
BuildRequires:  ros-humble-mrpt-maps >= 3.6.0
BuildRequires:  ros-humble-ros-environment
BuildRequires:  tbb-devel
BuildRequires:  ros-humble-ros-workspace
Provides:       %{name}-devel = %{version}-%{release}
Provides:       %{name}-doc = %{version}-%{release}
Provides:       %{name}-runtime = %{version}-%{release}

%if 0%{?with_tests}
BuildRequires:  ros-humble-ament-lint-auto
BuildRequires:  ros-humble-ament-lint-cmake
BuildRequires:  ros-humble-launch-testing-ament-cmake
BuildRequires:  ros-humble-launch-testing-ros
BuildRequires:  ros-humble-mola-launcher
BuildRequires:  ros-humble-mola-metric-maps
BuildRequires:  ros-humble-mola-test-datasets
BuildRequires:  ros-humble-mrpt-obs
BuildRequires:  ros-humble-nav-msgs
BuildRequires:  ros-humble-rclpy
BuildRequires:  ros-humble-ros2bag
BuildRequires:  ros-humble-rosbag2-interfaces
BuildRequires:  ros-humble-rosbag2-py
BuildRequires:  ros-humble-rosbag2-storage-mcap
BuildRequires:  ros-humble-sensor-msgs
%endif

%description
LIDAR odometry system based on MOLA and MRPT components

%prep
%autosetup -p1

%build
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
mkdir -p .obj-%{_target_platform} && cd .obj-%{_target_platform}
%cmake3 \
    -UINCLUDE_INSTALL_DIR \
    -ULIB_INSTALL_DIR \
    -USYSCONF_INSTALL_DIR \
    -USHARE_INSTALL_PREFIX \
    -ULIB_SUFFIX \
    -DCMAKE_INSTALL_PREFIX="/opt/ros/humble" \
    -DAMENT_PREFIX_PATH="/opt/ros/humble" \
    -DCMAKE_PREFIX_PATH="/opt/ros/humble" \
    -DSETUPTOOLS_DEB_LAYOUT=OFF \
%if !0%{?with_tests}
    -DBUILD_TESTING=OFF \
%endif
    ..

%make_build

%install
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
%make_install -C .obj-%{_target_platform}

%if 0%{?with_tests}
%check
# Look for a Makefile target with a name indicating that it runs tests
TEST_TARGET=$(%__make -qp -C .obj-%{_target_platform} | sed "s/^\(test\|check\):.*/\\1/;t f;d;:f;q0")
if [ -n "$TEST_TARGET" ]; then
# In case we're installing to a non-standard location, look for a setup.sh
# in the install tree and source it.  It will set things like
# CMAKE_PREFIX_PATH, PKG_CONFIG_PATH, and PYTHONPATH.
if [ -f "/opt/ros/humble/setup.sh" ]; then . "/opt/ros/humble/setup.sh"; fi
CTEST_OUTPUT_ON_FAILURE=1 \
    %make_build -C .obj-%{_target_platform} $TEST_TARGET || echo "RPM TESTS FAILED"
else echo "RPM TESTS SKIPPED"; fi
%endif

%files
/opt/ros/humble

%changelog
* Tue Dec 29 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.9.0-1
- Autogenerated by Bloom

* Fri Dec 11 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.8.0-1
- Autogenerated by Bloom

* Tue Dec 01 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.7.0-1
- Autogenerated by Bloom

* Fri Nov 20 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.6.0-1
- Autogenerated by Bloom

* Sun Nov 15 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.5.0-1
- Autogenerated by Bloom

* Sun Nov 01 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.4.0-1
- Autogenerated by Bloom

* Thu Oct 01 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.3.0-1
- Autogenerated by Bloom

* Fri Aug 21 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.2.0-1
- Autogenerated by Bloom

* Thu Aug 06 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.1.0-1
- Autogenerated by Bloom

* Fri Jul 17 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 3.0.0-1
- Autogenerated by Bloom

* Thu Jun 04 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 2.2.1-1
- Autogenerated by Bloom

* Mon May 11 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 2.2.0-1
- Autogenerated by Bloom

* Wed Apr 29 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 2.1.0-1
- Autogenerated by Bloom

* Thu Apr 02 2026 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 2.0.0-1
- Autogenerated by Bloom

* Mon Dec 29 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.3.1-1
- Autogenerated by Bloom

* Mon Dec 15 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.3.0-1
- Autogenerated by Bloom

* Sat Nov 08 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.2.2-1
- Autogenerated by Bloom

* Tue Oct 28 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.2.1-1
- Autogenerated by Bloom

* Tue Oct 21 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.2.0-1
- Autogenerated by Bloom

* Mon Oct 20 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.1.0-1
- Autogenerated by Bloom

* Mon Oct 13 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 1.0.0-1
- Autogenerated by Bloom

* Tue Aug 26 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.9.0-1
- Autogenerated by Bloom

* Fri Jun 06 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.8.0-1
- Autogenerated by Bloom

* Sun May 25 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.7.3-1
- Autogenerated by Bloom

* Wed Apr 23 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.7.2-1
- Autogenerated by Bloom

* Sat Mar 15 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.7.1-1
- Autogenerated by Bloom

* Sat Feb 22 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.7.0-1
- Autogenerated by Bloom

* Thu Feb 13 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.6.2-1
- Autogenerated by Bloom

* Sun Jan 26 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.6.1-1
- Autogenerated by Bloom

* Tue Jan 21 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.6.0-1
- Autogenerated by Bloom

* Thu Jan 16 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.5.4-1
- Autogenerated by Bloom

* Wed Jan 15 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.5.3-1
- Autogenerated by Bloom

* Sat Jan 11 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.5.2-1
- Autogenerated by Bloom

* Tue Jan 07 2025 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.5.1-1
- Autogenerated by Bloom

* Fri Dec 20 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.4.1-1
- Autogenerated by Bloom

* Wed Dec 18 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.4.0-1
- Autogenerated by Bloom

* Sun Sep 01 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.3.3-1
- Autogenerated by Bloom

* Mon Aug 26 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.3.2-1
- Autogenerated by Bloom

* Thu Aug 22 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.3.1-1
- Autogenerated by Bloom

* Wed Aug 14 2024 Jose-Luis Blanco-Claraco <joseluisblancoc@gmail.com> - 0.3.0-1
- Autogenerated by Bloom

