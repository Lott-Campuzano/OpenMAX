{
 "patcher": {
  "fileversion": 1,
  "appversion": {
   "major": 8,
   "minor": 5,
   "revision": 5,
   "architecture": "x64",
   "modernui": 1
  },
  "classnamespace": "box",
  "rect": [
   85.0,
   104.0,
   640.0,
   480.0
  ],
  "bglocked": 0,
  "openinpresentation": 1,
  "default_fontsize": 12.0,
  "default_fontface": 0,
  "default_fontname": "Arial",
  "gridonopen": 1,
  "gridsize": [
   15.0,
   15.0
  ],
  "gridsnaponopen": 1,
  "objectsnaponopen": 1,
  "statusbarvisible": 2,
  "toolbarvisible": 1,
  "lefttoolbarpinned": 0,
  "toptoolbarpinned": 0,
  "righttoolbarpinned": 0,
  "bottomtoolbarpinned": 0,
  "toolbars_unpinned_last_save": 0,
  "tallnewobj": 0,
  "boxanimatetime": 200,
  "enablehscroll": 1,
  "enablevscroll": 1,
  "devicewidth": 920,
  "description": "",
  "digest": "",
  "tags": "",
  "style": "",
  "subpatcher_template": "",
  "assistshowspatchername": 0,
  "boxes": [
   {
    "box": {
     "id": "obj-1",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      10,
      10,
      260,
      22
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      6,
      260,
      22
     ],
     "text": "OpenColor",
     "fontsize": 16,
     "fontface": 1
    }
   },
   {
    "box": {
     "id": "obj-2",
     "maxclass": "live.menu",
     "numinlets": 1,
     "numoutlets": 3,
     "patching_rect": [
      20,
      50,
      140,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      38,
      140,
      18
     ],
     "outlettype": [
      "",
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Modo",
       "parameter_shortname": "Modo",
       "parameter_type": 2,
       "parameter_enum": [
        "Color Bass",
        "Chiptune"
       ],
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_speedlim": 0.0
      }
     },
     "varname": "Modo"
    }
   },
   {
    "box": {
     "id": "obj-3",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      72,
      140,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      60,
      140,
      14
     ],
     "text": "Modo"
    }
   },
   {
    "box": {
     "id": "obj-4",
     "maxclass": "live.menu",
     "numinlets": 1,
     "numoutlets": 3,
     "patching_rect": [
      180,
      50,
      120,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      170,
      38,
      120,
      18
     ],
     "outlettype": [
      "",
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Osc",
       "parameter_shortname": "Osc",
       "parameter_type": 2,
       "parameter_enum": [
        "Pulse",
        "Square",
        "Saw",
        "Noise"
       ],
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_speedlim": 0.0
      }
     },
     "varname": "Osc"
    }
   },
   {
    "box": {
     "id": "obj-5",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      180,
      72,
      120,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      170,
      60,
      120,
      14
     ],
     "text": "Osc"
    }
   },
   {
    "box": {
     "id": "obj-6",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      20,
      90,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      78,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Bitcrush",
       "parameter_shortname": "Bitcrush",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 24.0,
       "parameter_initial": [
        4.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Bitcrush",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-7",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      141,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      129,
      80,
      14
     ],
     "text": "Bitcrush"
    }
   },
   {
    "box": {
     "id": "obj-8",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      80,
      90,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      78,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Arp rate",
       "parameter_shortname": "Arp rate",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 30.0,
       "parameter_initial": [
        8.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Arp rate",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-9",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      80,
      141,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      129,
      80,
      14
     ],
     "text": "Arp rate"
    }
   },
   {
    "box": {
     "id": "obj-10",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      140,
      90,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      78,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Filtro Hz",
       "parameter_shortname": "Filtro Hz",
       "parameter_type": 0,
       "parameter_mmin": 100.0,
       "parameter_mmax": 6000.0,
       "parameter_initial": [
        1200.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Filtro Hz",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-11",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      140,
      141,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      129,
      80,
      14
     ],
     "text": "Filtro Hz"
    }
   },
   {
    "box": {
     "id": "obj-12",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      138,
      100,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      126,
      100,
      14
     ],
     "text": "Bit   Arp   Filtro"
    }
   },
   {
    "box": {
     "id": "obj-13",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      20,
      158,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      146,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Resonancia",
       "parameter_shortname": "Resonancia",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.6
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Resonancia",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-14",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      209,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      197,
      80,
      14
     ],
     "text": "Resonancia"
    }
   },
   {
    "box": {
     "id": "obj-15",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      80,
      158,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      146,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Mix seco/wet",
       "parameter_shortname": "Mix seco/wet",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        50.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Mix seco/wet",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-16",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      80,
      209,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      197,
      80,
      14
     ],
     "text": "Mix seco/wet"
    }
   },
   {
    "box": {
     "id": "obj-17",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      140,
      158,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      146,
      44,
      47
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Nivel",
       "parameter_shortname": "Nivel",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0.8
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Nivel",
     "annotation": ""
    }
   },
   {
    "box": {
     "id": "obj-18",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      140,
      209,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      197,
      80,
      14
     ],
     "text": "Nivel"
    }
   },
   {
    "box": {
     "id": "obj-19",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      206,
      110,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      194,
      110,
      14
     ],
     "text": "Res   Mix   Nivel"
    }
   },
   {
    "box": {
     "id": "obj-20",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 2,
     "patching_rect": [
      20,
      250,
      60,
      20
     ],
     "outlettype": [
      "signal",
      "signal"
     ],
     "text": "plugin~"
    }
   },
   {
    "box": {
     "id": "obj-21",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      100,
      250,
      70,
      20
     ],
     "outlettype": [
      "signal"
     ],
     "text": "saw~ 220"
    }
   },
   {
    "box": {
     "id": "obj-22",
     "maxclass": "newobj",
     "numinlets": 0,
     "numoutlets": 1,
     "patching_rect": [
      190,
      250,
      60,
      20
     ],
     "outlettype": [
      "signal"
     ],
     "text": "noise~"
    }
   },
   {
    "box": {
     "id": "obj-23",
     "maxclass": "newobj",
     "numinlets": 3,
     "numoutlets": 1,
     "patching_rect": [
      270,
      250,
      80,
      20
     ],
     "outlettype": [
      "signal"
     ],
     "text": "selector~ 2"
    }
   },
   {
    "box": {
     "id": "obj-24",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      370,
      250,
      90,
      20
     ],
     "outlettype": [
      ""
     ],
     "text": "downsample~ 4"
    }
   },
   {
    "box": {
     "id": "obj-25",
     "maxclass": "newobj",
     "numinlets": 3,
     "numoutlets": 1,
     "patching_rect": [
      480,
      250,
      80,
      20
     ],
     "outlettype": [
      "signal"
     ],
     "text": "lores~ 1200 0.6"
    }
   },
   {
    "box": {
     "id": "obj-26",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      580,
      250,
      70,
      20
     ],
     "outlettype": [
      "signal"
     ],
     "text": "phasor~ 8"
    }
   },
   {
    "box": {
     "id": "obj-27",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      670,
      250,
      60,
      20
     ],
     "outlettype": [
      "Signal"
     ],
     "text": "*~ 0.5"
    }
   },
   {
    "box": {
     "id": "obj-28",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      750,
      250,
      60,
      20
     ],
     "outlettype": [
      "Signal"
     ],
     "text": "*~ 0.8"
    }
   },
   {
    "box": {
     "id": "obj-29",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 0,
     "patching_rect": [
      830,
      250,
      60,
      20
     ],
     "outlettype": [],
     "text": "plugout~"
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-4",
      0
     ],
     "destination": [
      "obj-23",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-21",
      0
     ],
     "destination": [
      "obj-23",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-22",
      0
     ],
     "destination": [
      "obj-23",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-6",
      0
     ],
     "destination": [
      "obj-24",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-23",
      0
     ],
     "destination": [
      "obj-24",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-24",
      0
     ],
     "destination": [
      "obj-25",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-10",
      0
     ],
     "destination": [
      "obj-25",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-13",
      0
     ],
     "destination": [
      "obj-25",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-8",
      0
     ],
     "destination": [
      "obj-26",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-26",
      0
     ],
     "destination": [
      "obj-27",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-15",
      0
     ],
     "destination": [
      "obj-27",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-25",
      0
     ],
     "destination": [
      "obj-28",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-17",
      0
     ],
     "destination": [
      "obj-28",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-28",
      0
     ],
     "destination": [
      "obj-29",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-28",
      0
     ],
     "destination": [
      "obj-29",
      1
     ],
     "order": 1
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0,
  "project": {
   "version": 1,
   "creationdate": 3879627391,
   "modificationdate": 3879627391,
   "viewrect": [
    0.0,
    0.0,
    300.0,
    500.0
   ],
   "autoorganize": 1,
   "hideprojectwindow": 1,
   "showdependencies": 1,
   "autolocalize": 0,
   "contents": {
    "patchers": {}
   },
   "layout": {},
   "searchpath": {},
   "detailsvisible": 0,
   "amxdtype": 1633771873,
   "readonly": 0,
   "devpathtype": 0,
   "devpath": ".",
   "sortmode": 0,
   "viewmode": 0,
   "includepackages": 0
  }
 }
}