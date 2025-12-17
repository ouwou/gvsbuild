#  Copyright (C) 2016 The Gvsbuild Authors
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, see <http://www.gnu.org/licenses/>.

import glob
import os

from gvsbuild.utils.base_builders import MakeGir, Meson
from gvsbuild.utils.base_expanders import Tarball
from gvsbuild.utils.base_project import Project, project_add


@project_add
class Libhandy(Tarball, Meson):
    def __init__(self):
        Project.__init__(
            self,
            "libhandy",
            version="1.8.3",
            archive_url="https://download.gnome.org/sources/libhandy/{major}.{minor}/libhandy-{version}.tar.xz",
            hash="05b497229073ff557f10b326e074c5066f8743a302d4820ab97bcb5cd2dab087",
            dependencies=["gtk3", "glib", "msys2"],
            patches=[
                "001-remove-automatic-cleanup.patch",
            ],
        )

        if self.opts.enable_gi:
            self.add_dependency("gobject-introspection")
            enable_gi = "enabled"
        else:
            enable_gi = "disabled"

        self.add_param(f"-Dintrospection={enable_gi}")
        self.add_param("-Dglade_catalog=disabled")
        self.add_param("-Dexamples=false")
        self.add_param("-Dtests=false")
        self.add_param("-Dvapi=false")

    def build(self):
        Meson.build(self)
        self.install(r".\COPYING share\doc\libhandy")
