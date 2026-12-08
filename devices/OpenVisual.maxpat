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
  "devicewidth": 1000,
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
     "text": "OpenVisual",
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
      200,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      38,
      200,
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
        "Letras (marcadas)",
        "Texto plano (auto)",
        "SVG (sin letra)"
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
      200,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      60,
      200,
      14
     ],
     "text": "Modo"
    }
   },
   {
    "box": {
     "id": "obj-4",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      240,
      50,
      300,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      230,
      38,
      300,
      18
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 0,
     "text": "letras.txt"
    }
   },
   {
    "box": {
     "id": "obj-5",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      240,
      78,
      300,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      230,
      66,
      300,
      18
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 0,
     "text": "fondo.svg"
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
      110,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      98,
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
       "parameter_longname": "Color R",
       "parameter_shortname": "Color R",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 255.0,
       "parameter_initial": [
        255.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Color R",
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
      161,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      149,
      80,
      14
     ],
     "text": "Color R"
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
      110,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      98,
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
       "parameter_longname": "Color G",
       "parameter_shortname": "Color G",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 255.0,
       "parameter_initial": [
        255.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Color G",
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
      161,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      70,
      149,
      80,
      14
     ],
     "text": "Color G"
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
      110,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      98,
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
       "parameter_longname": "Color B",
       "parameter_shortname": "Color B",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 255.0,
       "parameter_initial": [
        255.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Color B",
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
      161,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      130,
      149,
      80,
      14
     ],
     "text": "Color B"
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
      158,
      40,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      146,
      40,
      14
     ],
     "text": "R   G   B"
    }
   },
   {
    "box": {
     "id": "obj-13",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      80,
      158,
      20,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      90,
      146,
      20,
      14
     ],
     "text": "G"
    }
   },
   {
    "box": {
     "id": "obj-14",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      140,
      158,
      20,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      150,
      146,
      20,
      14
     ],
     "text": "B"
    }
   },
   {
    "box": {
     "id": "obj-15",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      20,
      168,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      156,
      16,
      16
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Grano",
       "parameter_shortname": "Grano",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Grano",
     "rounded": 32.0,
     "annotation": "Activa/desactiva grano."
    }
   },
   {
    "box": {
     "id": "obj-16",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      188,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      12,
      174,
      50,
      14
     ],
     "text": "Grano"
    }
   },
   {
    "box": {
     "id": "obj-17",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      50,
      166,
      60,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      40,
      154,
      60,
      20
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Grano amt",
       "parameter_shortname": "Grano amt",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        15.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Grano amt",
     "annotation": "Cantidad de grano."
    }
   },
   {
    "box": {
     "id": "obj-18",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      50,
      190,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      40,
      174,
      60,
      14
     ],
     "text": "Grano cantidad"
    }
   },
   {
    "box": {
     "id": "obj-19",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      130,
      168,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      120,
      156,
      16,
      16
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Aber. Cromatica",
       "parameter_shortname": "Aber. Cromatica",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Aber. Cromatica",
     "rounded": 32.0,
     "annotation": "Activa/desactiva cromatica."
    }
   },
   {
    "box": {
     "id": "obj-20",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      130,
      188,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      122,
      174,
      50,
      14
     ],
     "text": "Aber. Cromatica"
    }
   },
   {
    "box": {
     "id": "obj-21",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      160,
      166,
      60,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      150,
      154,
      60,
      20
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Aber. Cromatica amt",
       "parameter_shortname": "Aber. Cromatica amt",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 20.0,
       "parameter_initial": [
        3.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Aber. Cromatica amt",
     "annotation": "Cantidad de cromatica."
    }
   },
   {
    "box": {
     "id": "obj-22",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      160,
      190,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      150,
      174,
      60,
      14
     ],
     "text": "Aber. Cromatica cantidad"
    }
   },
   {
    "box": {
     "id": "obj-23",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      240,
      168,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      230,
      156,
      16,
      16
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Ojo de Pez",
       "parameter_shortname": "Ojo de Pez",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Ojo de Pez",
     "rounded": 32.0,
     "annotation": "Activa/desactiva fisheye."
    }
   },
   {
    "box": {
     "id": "obj-24",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      240,
      188,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      232,
      174,
      50,
      14
     ],
     "text": "Ojo de Pez"
    }
   },
   {
    "box": {
     "id": "obj-25",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      270,
      166,
      60,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      260,
      154,
      60,
      20
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Ojo de Pez amt",
       "parameter_shortname": "Ojo de Pez amt",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 100.0,
       "parameter_initial": [
        60.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Ojo de Pez amt",
     "annotation": "Cantidad de fisheye."
    }
   },
   {
    "box": {
     "id": "obj-26",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      270,
      190,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      260,
      174,
      60,
      14
     ],
     "text": "Ojo de Pez cantidad"
    }
   },
   {
    "box": {
     "id": "obj-27",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      350,
      168,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      340,
      156,
      16,
      16
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Desenfoque Gaussiano",
       "parameter_shortname": "Desenfoque Gaussiano",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Desenfoque Gaussiano",
     "rounded": 32.0,
     "annotation": "Activa/desactiva gaussiano."
    }
   },
   {
    "box": {
     "id": "obj-28",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      350,
      188,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      342,
      174,
      50,
      14
     ],
     "text": "Desenfoque Gaussiano"
    }
   },
   {
    "box": {
     "id": "obj-29",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      380,
      166,
      60,
      20
     ],
     "presentation": 1,
     "presentation_rect": [
      370,
      154,
      60,
      20
     ],
     "outlettype": [
      "",
      "float"
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Desenfoque Gaussiano amt",
       "parameter_shortname": "Desenfoque Gaussiano amt",
       "parameter_type": 0,
       "parameter_mmin": 0.0,
       "parameter_mmax": 25.0,
       "parameter_initial": [
        4.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Desenfoque Gaussiano amt",
     "annotation": "Cantidad de gaussiano."
    }
   },
   {
    "box": {
     "id": "obj-30",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      380,
      190,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      370,
      174,
      60,
      14
     ],
     "text": "Desenfoque Gaussiano cantidad"
    }
   },
   {
    "box": {
     "id": "obj-31",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      470,
      168,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      460,
      156,
      16,
      16
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Sync Transporte",
       "parameter_shortname": "Sync Transporte",
       "parameter_type": 2,
       "parameter_enum": [
        "off",
        "on"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial": [
        1
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Sync Transporte",
     "rounded": 32.0,
     "annotation": "Sincroniza con el transporte de Ableton."
    }
   },
   {
    "box": {
     "id": "obj-32",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      470,
      188,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      472,
      174,
      80,
      14
     ],
     "text": "Sync Transporte"
    }
   },
   {
    "box": {
     "id": "obj-33",
     "maxclass": "live.button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      520,
      166,
      90,
      24
     ],
     "presentation": 1,
     "presentation_rect": [
      510,
      154,
      90,
      24
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Iniciar Motor",
       "parameter_shortname": "Iniciar Motor",
       "parameter_type": 2,
       "parameter_enum": [
        "off"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial_enable": 1
      }
     },
     "varname": "Iniciar Motor",
     "annotation": "Lanza el motor OpenCV con los valores actuales."
    }
   },
   {
    "box": {
     "id": "obj-34",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      520,
      194,
      90,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      510,
      178,
      90,
      14
     ],
     "text": "Iniciar Motor"
    }
   },
   {
    "box": {
     "id": "obj-35",
     "maxclass": "live.button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      620,
      166,
      90,
      24
     ],
     "presentation": 1,
     "presentation_rect": [
      610,
      154,
      90,
      24
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Detener Motor",
       "parameter_shortname": "Detener Motor",
       "parameter_type": 2,
       "parameter_enum": [
        "off"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial_enable": 1
      }
     },
     "varname": "Detener Motor",
     "annotation": "Detiene el motor OpenCV."
    }
   },
   {
    "box": {
     "id": "obj-36",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      620,
      194,
      90,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      610,
      178,
      90,
      14
     ],
     "text": "Detener Motor"
    }
   },
   {
    "box": {
     "id": "obj-37",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      40,
      110,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      28,
      110,
      14
     ],
     "text": "Archivo de letras:"
    }
   },
   {
    "box": {
     "id": "obj-38",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      68,
      80,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      56,
      80,
      14
     ],
     "text": "Archivo SVG:"
    }
   },
   {
    "box": {
     "id": "obj-39",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      700,
      50,
      40,
      20
     ],
     "outlettype": [
      ""
     ],
     "text": "live.object live_set current_song_time"
    }
   },
   {
    "box": {
     "id": "obj-40",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      700,
      24,
      30,
      14
     ],
     "text": "get",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-41",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      700,
      0,
      50,
      14
     ],
     "outlettype": [
      ""
     ],
     "text": "metro 200"
    }
   },
   {
    "box": {
     "id": "obj-42",
     "maxclass": "newobj",
     "numinlets": 3,
     "numoutlets": 2,
     "patching_rect": [
      740,
      120,
      230,
      110
     ],
     "outlettype": [
      "",
      ""
     ],
     "text": "import sys, os, subprocess\nsrc = r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\src\"\nif src not in sys.path: sys.path.insert(0, src)\nfrom openvisual_bridge import control_default, escribir_control, Bridge\n_br = Bridge(r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\", r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\src\\openvisual_engine.py\", r\"C:\\Users\\PC\\AppData\\Local\\Programs\\Python\\Python313\\python.exe\")\nstate = control_default(); proc = None\ndef float(x):\n    global state\n    state[\"time\"] = float(x); escribir_control(state, r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\")\ndef anything(name, *args):\n    global state\n    _br.apply(state, name, args); escribir_control(state, r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\")\ndef bang():\n    global proc, state\n    state[\"running\"] = True; escribir_control(state, r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\")\n    proc = subprocess.Popen([r\"C:\\Users\\PC\\AppData\\Local\\Programs\\Python\\Python313\\python.exe\", r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\src\\openvisual_engine.py\", \"--control\", r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\"])\ndef stop():\n    global proc, state\n    state[\"running\"] = False; escribir_control(state, r\"C:\\Users\\PC\\OneDrive\\Documentos\\Proyecto predeterminado\\OpenCreativa\\devices\\openvisual_control.json\")\n    if proc:\n        try: proc.terminate()\n        except Exception: pass\n        proc = None\n"
    }
   },
   {
    "box": {
     "id": "obj-43",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      320,
      150,
      14
     ],
     "text": "prepend set_mode",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-44",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      340,
      150,
      14
     ],
     "text": "prepend set_lyrics",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-45",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      360,
      150,
      14
     ],
     "text": "prepend set_svg",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-46",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      380,
      150,
      14
     ],
     "text": "prepend set_r",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-47",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      400,
      150,
      14
     ],
     "text": "prepend set_g",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-48",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      420,
      150,
      14
     ],
     "text": "prepend set_b",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-49",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      440,
      150,
      14
     ],
     "text": "prepend set_grain",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-50",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      460,
      150,
      14
     ],
     "text": "prepend set_grain_amt",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-51",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      480,
      150,
      14
     ],
     "text": "prepend set_chromatic",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-52",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      500,
      150,
      14
     ],
     "text": "prepend set_chromatic_amt",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-53",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      520,
      150,
      14
     ],
     "text": "prepend set_fisheye",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-54",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      540,
      150,
      14
     ],
     "text": "prepend set_fisheye_amt",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-55",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      560,
      150,
      14
     ],
     "text": "prepend set_gaussian",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-56",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      20,
      580,
      150,
      14
     ],
     "text": "prepend set_gaussian_amt",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-57",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      520,
      144,
      50,
      14
     ],
     "text": "launch",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-58",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      620,
      144,
      40,
      14
     ],
     "text": "stop",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-59",
     "maxclass": "jit.pwindow",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      760,
      50,
      200,
      150
     ],
     "outlettype": []
    }
   },
   {
    "box": {
     "id": "obj-60",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      760,
      204,
      240,
      24
     ],
     "presentation": 1,
     "presentation_rect": [
      760,
      190,
      240,
      24
     ],
     "text": "Preview (el motor renderiza en ventana OpenCV aparte)"
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-43",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-43",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-4",
      0
     ],
     "destination": [
      "obj-44",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-44",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-5",
      0
     ],
     "destination": [
      "obj-45",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-45",
      0
     ],
     "destination": [
      "obj-42",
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
      "obj-46",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-46",
      0
     ],
     "destination": [
      "obj-42",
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
      "obj-47",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-47",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-48",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-48",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-49",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-49",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-50",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-50",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-19",
      0
     ],
     "destination": [
      "obj-51",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-51",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-52",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-52",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-53",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-53",
      0
     ],
     "destination": [
      "obj-42",
      2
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
      "obj-54",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-54",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-27",
      0
     ],
     "destination": [
      "obj-55",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-55",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-29",
      0
     ],
     "destination": [
      "obj-56",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-56",
      0
     ],
     "destination": [
      "obj-42",
      2
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-39",
      0
     ],
     "destination": [
      "obj-42",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-41",
      0
     ],
     "destination": [
      "obj-40",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-40",
      0
     ],
     "destination": [
      "obj-39",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-33",
      0
     ],
     "destination": [
      "obj-57",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-35",
      0
     ],
     "destination": [
      "obj-58",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-57",
      0
     ],
     "destination": [
      "obj-42",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-58",
      0
     ],
     "destination": [
      "obj-42",
      1
     ],
     "order": 0
    }
   }
  ],
  "dependency_cache": [],
  "autosave": 0,
  "project": {
   "version": 1,
   "creationdate": 3879533898,
   "modificationdate": 3879533898,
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