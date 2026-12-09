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
  "devicewidth": 720,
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
      320,
      22
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      6,
      320,
      22
     ],
     "text": "OpenGenius",
     "fontsize": 16,
     "fontface": 1
    }
   },
   {
    "box": {
     "id": "obj-2",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      40,
      260,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      28,
      260,
      14
     ],
     "text": "Describe el sonido que buscas:"
    }
   },
   {
    "box": {
     "id": "obj-3",
     "maxclass": "live.text",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      20,
      54,
      460,
      44
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      42,
      460,
      44
     ],
     "text": "",
     "parameter_enable": 0
    }
   },
   {
    "box": {
     "id": "obj-4",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      108,
      40,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      96,
      40,
      14
     ],
     "text": "Tipo:"
    }
   },
   {
    "box": {
     "id": "obj-5",
     "maxclass": "live.menu",
     "numinlets": 1,
     "numoutlets": 3,
     "patching_rect": [
      70,
      102,
      150,
      18
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      90,
      150,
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
       "parameter_longname": "Tipo",
       "parameter_shortname": "Tipo",
       "parameter_type": 2,
       "parameter_enum": [
        "Todo",
        "Sonido",
        "Loop",
        "Batería"
       ],
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_speedlim": 0.0
      }
     },
     "varname": "Tipo"
    }
   },
   {
    "box": {
     "id": "obj-6",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      70,
      124,
      150,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      60,
      112,
      150,
      14
     ],
     "text": "Tipo"
    }
   },
   {
    "box": {
     "id": "obj-7",
     "maxclass": "live.button",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      240,
      100,
      130,
      26
     ],
     "presentation": 1,
     "presentation_rect": [
      230,
      88,
      130,
      26
     ],
     "outlettype": [
      ""
     ],
     "parameter_enable": 1,
     "saved_attribute_attributes": {
      "valueof": {
       "parameter_linknames": 1,
       "parameter_longname": "Crear 3 pistas",
       "parameter_shortname": "Crear 3 pistas",
       "parameter_type": 2,
       "parameter_enum": [
        "off"
       ],
       "parameter_mmax": 1.0,
       "parameter_initial_enable": 1
      }
     },
     "varname": "Crear 3 pistas",
     "annotation": "Crea 3 pistas usando solo dispositivos de Ableton"
    }
   },
   {
    "box": {
     "id": "obj-8",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      240,
      130,
      130,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      230,
      114,
      130,
      14
     ],
     "text": "Crear"
    }
   },
   {
    "box": {
     "id": "obj-9",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      142,
      80,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      130,
      80,
      14
     ],
     "text": "Resultado:"
    }
   },
   {
    "box": {
     "id": "obj-10",
     "maxclass": "live.text",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      20,
      156,
      460,
      44
     ],
     "presentation": 1,
     "presentation_rect": [
      20,
      144,
      460,
      44
     ],
     "text": "Esperando instruccion...",
     "parameter_enable": 0
    }
   },
   {
    "box": {
     "id": "obj-11",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      510,
      40,
      220,
      220
     ],
     "outlettype": [
      ""
     ],
     "text": "var desc = \"\";\nvar tipo = \"Todo\";\n\nfunction msg_string(s) {\n    desc = String(s);\n}\n\nfunction anything(name, args) {\n    if (name === \"set_tipo\") {\n        tipo = String(args[0]);\n    } else if (name === \"create\") {\n        createTracks();\n    }\n}\n\nfunction createTracks() {\n    var api = new LiveAPI(this.patcher, notify);\n    api.path = \"live_set\";\n    var indices = [];\n    for (var i = 0; i < 3; i++) {\n        var idx = api.call(\"count\", \"tracks\");\n        api.call(\"create_midi_track\", idx);\n        indices.push(idx);\n    }\n    if (tipo === \"Bateria\" || tipo === \"Todo\") {\n        addDevice(indices[0], \"Drum Rack\");\n        setTrackName(indices[0], \"Drum Kit: \" + desc);\n    }\n    if (tipo === \"Sonido\" || tipo === \"Todo\") {\n        addDevice(indices[1], \"Operator\");\n        setTrackName(indices[1], \"Sonido: \" + desc);\n    }\n    if (tipo === \"Loop\" || tipo === \"Todo\") {\n        api.path = \"live_set tracks \" + indices[2];\n        api.call(\"create_audio_clip\", 0, 4);\n        setTrackName(indices[2], \"Loop: \" + desc);\n    }\n    outlet(0, \"Creado: \" + tipo + \" | \" + desc);\n    api.close();\n}\n\nfunction addDevice(trackIdx, deviceName) {\n    var api = new LiveAPI(this.patcher, notify);\n    api.path = \"live_set tracks \" + trackIdx + \" devices\";\n    api.call(\"add_device\", deviceName);\n    api.close();\n}\n\nfunction setTrackName(trackIdx, name) {\n    var api = new LiveAPI(this.patcher, notify);\n    api.path = \"live_set tracks \" + trackIdx;\n    api.set(\"name\", name);\n    api.close();\n}\n\nfunction notify() {}\n"
    }
   },
   {
    "box": {
     "id": "obj-12",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      230,
      130,
      120,
      14
     ],
     "text": "prepend set_tipo",
     "outlettype": [
      ""
     ]
    }
   },
   {
    "box": {
     "id": "obj-13",
     "maxclass": "message",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      240,
      130,
      50,
      14
     ],
     "text": "create",
     "outlettype": [
      ""
     ]
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-3",
      0
     ],
     "destination": [
      "obj-11",
      0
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
      "obj-12",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-12",
      0
     ],
     "destination": [
      "obj-11",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-7",
      0
     ],
     "destination": [
      "obj-13",
      0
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
      "obj-11",
      1
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-11",
      0
     ],
     "destination": [
      "obj-10",
      0
     ],
     "order": 0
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