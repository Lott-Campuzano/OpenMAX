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
  "devicewidth": 440,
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
      180,
      22
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      6,
      180,
      22
     ],
     "text": "OpenDrummer",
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
      60,
      120,
      15
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      38,
      120,
      15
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
       "parameter_longname": "Pattern",
       "parameter_shortname": "Pattern",
       "parameter_type": 2,
       "parameter_enum": [
        "Rock",
        "Funk",
        "Techno",
        "Hip Hop",
        "Breaks"
       ],
       "parameter_initial": [
        0
       ],
       "parameter_initial_enable": 1,
       "parameter_speedlim": 0.0
      }
     },
     "varname": "Pattern"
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
      79,
      120,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      57,
      120,
      14
     ],
     "text": "Pattern"
    }
   },
   {
    "box": {
     "id": "obj-4",
     "maxclass": "live.toggle",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      170,
      58,
      16,
      16
     ],
     "presentation": 1,
     "presentation_rect": [
      150,
      36,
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
       "parameter_longname": "Run",
       "parameter_shortname": "Run",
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
     "varname": "Run",
     "rounded": 32.0,
     "annotation": "Arranca y detiene la secuencia."
    }
   },
   {
    "box": {
     "id": "obj-5",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      170,
      78,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      172,
      37,
      50,
      14
     ],
     "text": "Run"
    }
   },
   {
    "box": {
     "id": "obj-6",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      220,
      58,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      210,
      34,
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
       "parameter_longname": "Velocity",
       "parameter_shortname": "Velocity",
       "parameter_type": 0,
       "parameter_mmin": 1.0,
       "parameter_mmax": 127.0,
       "parameter_initial": [
        100.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Velocity",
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
      220,
      109,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      210,
      85,
      80,
      14
     ],
     "text": "Velocity"
    }
   },
   {
    "box": {
     "id": "obj-8",
     "maxclass": "live.dial",
     "numinlets": 1,
     "numoutlets": 2,
     "patching_rect": [
      290,
      58,
      44,
      47
     ],
     "presentation": 1,
     "presentation_rect": [
      280,
      34,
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
       "parameter_longname": "Decay",
       "parameter_shortname": "Decay",
       "parameter_type": 0,
       "parameter_mmin": 10.0,
       "parameter_mmax": 1000.0,
       "parameter_initial": [
        100.0
       ],
       "parameter_initial_enable": 1
      }
     },
     "varname": "Decay",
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
      290,
      109,
      70,
      14
     ],
     "presentation": 1,
     "presentation_rect": [
      280,
      85,
      80,
      14
     ],
     "text": "Decay"
    }
   },
   {
    "box": {
     "id": "obj-10",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      20,
      130,
      260,
      34
     ],
     "presentation": 1,
     "presentation_rect": [
      10,
      112,
      320,
      34
     ],
     "text": "Sincronizado con el transporte de Live:\npulsa Play y Run para que suene."
    }
   },
   {
    "box": {
     "id": "obj-11",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 1,
     "patching_rect": [
      48,
      99,
      42,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "midiin"
    }
   },
   {
    "box": {
     "id": "obj-12",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      48,
      188,
      221,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "metro 16n @autostart 0 @quantize 16n"
    }
   },
   {
    "box": {
     "id": "obj-13",
     "maxclass": "newobj",
     "numinlets": 5,
     "numoutlets": 4,
     "patching_rect": [
      48,
      234,
      77,
      22
     ],
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "text": "counter 0 15"
    }
   },
   {
    "box": {
     "id": "obj-14",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      48,
      264,
      32,
      22
     ],
     "outlettype": [
      ""
     ],
     "text": "* 16"
    }
   },
   {
    "box": {
     "id": "obj-15",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      48.0,
      336.0,
      30.0,
      22.0
     ],
     "outlettype": [
      ""
     ],
     "text": "+ 0"
    }
   },
   {
    "box": {
     "id": "obj-16",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 2,
     "patching_rect": [
      48.0,
      408.0,
      52.0,
      22.0
     ],
     "outlettype": [
      "",
      ""
     ],
     "text": "select 0"
    }
   },
   {
    "box": {
     "id": "obj-17",
     "maxclass": "newobj",
     "numinlets": 3,
     "numoutlets": 2,
     "patching_rect": [
      192.0,
      234.0,
      110.0,
      22.0
     ],
     "outlettype": [
      "",
      ""
     ],
     "text": "makenote 100 100"
    }
   },
   {
    "box": {
     "id": "obj-18",
     "maxclass": "newobj",
     "numinlets": 2,
     "numoutlets": 1,
     "patching_rect": [
      192.0,
      280.0,
      56.0,
      22.0
     ],
     "outlettype": [
      ""
     ],
     "text": "pack 0 0"
    }
   },
   {
    "box": {
     "id": "obj-19",
     "maxclass": "newobj",
     "numinlets": 7,
     "numoutlets": 2,
     "patching_rect": [
      192.0,
      326.0,
      105.0,
      22.0
     ],
     "outlettype": [
      "",
      ""
     ],
     "text": "midiformat"
    }
   },
   {
    "box": {
     "id": "obj-20",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      192,
      372,
      49,
      22
     ],
     "outlettype": [],
     "text": "midiout"
    }
   },
   {
    "box": {
     "id": "obj-21",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 4,
     "patching_rect": [
      192.0,
      418.0,
      66.0,
      22.0
     ],
     "text": "coll kick @embed 1 @embed 1",
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "coll_data": {
      "count": 80,
      "data": [
       {
        "key": 0,
        "value": [
         36
        ]
       },
       {
        "key": 1,
        "value": [
         0
        ]
       },
       {
        "key": 2,
        "value": [
         0
        ]
       },
       {
        "key": 3,
        "value": [
         0
        ]
       },
       {
        "key": 4,
        "value": [
         0
        ]
       },
       {
        "key": 5,
        "value": [
         0
        ]
       },
       {
        "key": 6,
        "value": [
         0
        ]
       },
       {
        "key": 7,
        "value": [
         0
        ]
       },
       {
        "key": 8,
        "value": [
         36
        ]
       },
       {
        "key": 9,
        "value": [
         0
        ]
       },
       {
        "key": 10,
        "value": [
         0
        ]
       },
       {
        "key": 11,
        "value": [
         0
        ]
       },
       {
        "key": 12,
        "value": [
         0
        ]
       },
       {
        "key": 13,
        "value": [
         0
        ]
       },
       {
        "key": 14,
        "value": [
         0
        ]
       },
       {
        "key": 15,
        "value": [
         0
        ]
       },
       {
        "key": 16,
        "value": [
         36
        ]
       },
       {
        "key": 17,
        "value": [
         0
        ]
       },
       {
        "key": 18,
        "value": [
         0
        ]
       },
       {
        "key": 19,
        "value": [
         0
        ]
       },
       {
        "key": 20,
        "value": [
         0
        ]
       },
       {
        "key": 21,
        "value": [
         0
        ]
       },
       {
        "key": 22,
        "value": [
         36
        ]
       },
       {
        "key": 23,
        "value": [
         0
        ]
       },
       {
        "key": 24,
        "value": [
         0
        ]
       },
       {
        "key": 25,
        "value": [
         0
        ]
       },
       {
        "key": 26,
        "value": [
         36
        ]
       },
       {
        "key": 27,
        "value": [
         0
        ]
       },
       {
        "key": 28,
        "value": [
         0
        ]
       },
       {
        "key": 29,
        "value": [
         0
        ]
       },
       {
        "key": 30,
        "value": [
         0
        ]
       },
       {
        "key": 31,
        "value": [
         0
        ]
       },
       {
        "key": 32,
        "value": [
         36
        ]
       },
       {
        "key": 33,
        "value": [
         0
        ]
       },
       {
        "key": 34,
        "value": [
         0
        ]
       },
       {
        "key": 35,
        "value": [
         0
        ]
       },
       {
        "key": 36,
        "value": [
         36
        ]
       },
       {
        "key": 37,
        "value": [
         0
        ]
       },
       {
        "key": 38,
        "value": [
         0
        ]
       },
       {
        "key": 39,
        "value": [
         0
        ]
       },
       {
        "key": 40,
        "value": [
         36
        ]
       },
       {
        "key": 41,
        "value": [
         0
        ]
       },
       {
        "key": 42,
        "value": [
         0
        ]
       },
       {
        "key": 43,
        "value": [
         0
        ]
       },
       {
        "key": 44,
        "value": [
         36
        ]
       },
       {
        "key": 45,
        "value": [
         0
        ]
       },
       {
        "key": 46,
        "value": [
         0
        ]
       },
       {
        "key": 47,
        "value": [
         0
        ]
       },
       {
        "key": 48,
        "value": [
         36
        ]
       },
       {
        "key": 49,
        "value": [
         0
        ]
       },
       {
        "key": 50,
        "value": [
         0
        ]
       },
       {
        "key": 51,
        "value": [
         0
        ]
       },
       {
        "key": 52,
        "value": [
         0
        ]
       },
       {
        "key": 53,
        "value": [
         0
        ]
       },
       {
        "key": 54,
        "value": [
         0
        ]
       },
       {
        "key": 55,
        "value": [
         36
        ]
       },
       {
        "key": 56,
        "value": [
         0
        ]
       },
       {
        "key": 57,
        "value": [
         0
        ]
       },
       {
        "key": 58,
        "value": [
         36
        ]
       },
       {
        "key": 59,
        "value": [
         0
        ]
       },
       {
        "key": 60,
        "value": [
         0
        ]
       },
       {
        "key": 61,
        "value": [
         0
        ]
       },
       {
        "key": 62,
        "value": [
         0
        ]
       },
       {
        "key": 63,
        "value": [
         0
        ]
       },
       {
        "key": 64,
        "value": [
         36
        ]
       },
       {
        "key": 65,
        "value": [
         0
        ]
       },
       {
        "key": 66,
        "value": [
         0
        ]
       },
       {
        "key": 67,
        "value": [
         0
        ]
       },
       {
        "key": 68,
        "value": [
         0
        ]
       },
       {
        "key": 69,
        "value": [
         0
        ]
       },
       {
        "key": 70,
        "value": [
         0
        ]
       },
       {
        "key": 71,
        "value": [
         0
        ]
       },
       {
        "key": 72,
        "value": [
         0
        ]
       },
       {
        "key": 73,
        "value": [
         0
        ]
       },
       {
        "key": 74,
        "value": [
         36
        ]
       },
       {
        "key": 75,
        "value": [
         0
        ]
       },
       {
        "key": 76,
        "value": [
         0
        ]
       },
       {
        "key": 77,
        "value": [
         0
        ]
       },
       {
        "key": 78,
        "value": [
         0
        ]
       },
       {
        "key": 79,
        "value": [
         0
        ]
       }
      ]
     },
     "saved_object_attributes": {
      "embed": 1,
      "precision": 6
     }
    }
   },
   {
    "box": {
     "id": "obj-22",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 4,
     "patching_rect": [
      282.0,
      129.0,
      66.0,
      22.0
     ],
     "text": "coll snare @embed 1 @embed 1",
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "coll_data": {
      "count": 80,
      "data": [
       {
        "key": 0,
        "value": [
         0
        ]
       },
       {
        "key": 1,
        "value": [
         0
        ]
       },
       {
        "key": 2,
        "value": [
         0
        ]
       },
       {
        "key": 3,
        "value": [
         0
        ]
       },
       {
        "key": 4,
        "value": [
         38
        ]
       },
       {
        "key": 5,
        "value": [
         0
        ]
       },
       {
        "key": 6,
        "value": [
         0
        ]
       },
       {
        "key": 7,
        "value": [
         0
        ]
       },
       {
        "key": 8,
        "value": [
         0
        ]
       },
       {
        "key": 9,
        "value": [
         0
        ]
       },
       {
        "key": 10,
        "value": [
         0
        ]
       },
       {
        "key": 11,
        "value": [
         0
        ]
       },
       {
        "key": 12,
        "value": [
         38
        ]
       },
       {
        "key": 13,
        "value": [
         0
        ]
       },
       {
        "key": 14,
        "value": [
         0
        ]
       },
       {
        "key": 15,
        "value": [
         0
        ]
       },
       {
        "key": 16,
        "value": [
         0
        ]
       },
       {
        "key": 17,
        "value": [
         0
        ]
       },
       {
        "key": 18,
        "value": [
         0
        ]
       },
       {
        "key": 19,
        "value": [
         0
        ]
       },
       {
        "key": 20,
        "value": [
         38
        ]
       },
       {
        "key": 21,
        "value": [
         0
        ]
       },
       {
        "key": 22,
        "value": [
         0
        ]
       },
       {
        "key": 23,
        "value": [
         0
        ]
       },
       {
        "key": 24,
        "value": [
         0
        ]
       },
       {
        "key": 25,
        "value": [
         0
        ]
       },
       {
        "key": 26,
        "value": [
         0
        ]
       },
       {
        "key": 27,
        "value": [
         0
        ]
       },
       {
        "key": 28,
        "value": [
         38
        ]
       },
       {
        "key": 29,
        "value": [
         0
        ]
       },
       {
        "key": 30,
        "value": [
         0
        ]
       },
       {
        "key": 31,
        "value": [
         0
        ]
       },
       {
        "key": 32,
        "value": [
         0
        ]
       },
       {
        "key": 33,
        "value": [
         0
        ]
       },
       {
        "key": 34,
        "value": [
         0
        ]
       },
       {
        "key": 35,
        "value": [
         0
        ]
       },
       {
        "key": 36,
        "value": [
         0
        ]
       },
       {
        "key": 37,
        "value": [
         0
        ]
       },
       {
        "key": 38,
        "value": [
         0
        ]
       },
       {
        "key": 39,
        "value": [
         0
        ]
       },
       {
        "key": 40,
        "value": [
         38
        ]
       },
       {
        "key": 41,
        "value": [
         0
        ]
       },
       {
        "key": 42,
        "value": [
         0
        ]
       },
       {
        "key": 43,
        "value": [
         0
        ]
       },
       {
        "key": 44,
        "value": [
         0
        ]
       },
       {
        "key": 45,
        "value": [
         0
        ]
       },
       {
        "key": 46,
        "value": [
         0
        ]
       },
       {
        "key": 47,
        "value": [
         0
        ]
       },
       {
        "key": 48,
        "value": [
         0
        ]
       },
       {
        "key": 49,
        "value": [
         0
        ]
       },
       {
        "key": 50,
        "value": [
         0
        ]
       },
       {
        "key": 51,
        "value": [
         0
        ]
       },
       {
        "key": 52,
        "value": [
         38
        ]
       },
       {
        "key": 53,
        "value": [
         0
        ]
       },
       {
        "key": 54,
        "value": [
         0
        ]
       },
       {
        "key": 55,
        "value": [
         0
        ]
       },
       {
        "key": 56,
        "value": [
         0
        ]
       },
       {
        "key": 57,
        "value": [
         0
        ]
       },
       {
        "key": 58,
        "value": [
         0
        ]
       },
       {
        "key": 59,
        "value": [
         0
        ]
       },
       {
        "key": 60,
        "value": [
         38
        ]
       },
       {
        "key": 61,
        "value": [
         0
        ]
       },
       {
        "key": 62,
        "value": [
         0
        ]
       },
       {
        "key": 63,
        "value": [
         0
        ]
       },
       {
        "key": 64,
        "value": [
         0
        ]
       },
       {
        "key": 65,
        "value": [
         0
        ]
       },
       {
        "key": 66,
        "value": [
         0
        ]
       },
       {
        "key": 67,
        "value": [
         0
        ]
       },
       {
        "key": 68,
        "value": [
         38
        ]
       },
       {
        "key": 69,
        "value": [
         0
        ]
       },
       {
        "key": 70,
        "value": [
         0
        ]
       },
       {
        "key": 71,
        "value": [
         0
        ]
       },
       {
        "key": 72,
        "value": [
         0
        ]
       },
       {
        "key": 73,
        "value": [
         0
        ]
       },
       {
        "key": 74,
        "value": [
         0
        ]
       },
       {
        "key": 75,
        "value": [
         38
        ]
       },
       {
        "key": 76,
        "value": [
         38
        ]
       },
       {
        "key": 77,
        "value": [
         0
        ]
       },
       {
        "key": 78,
        "value": [
         0
        ]
       },
       {
        "key": 79,
        "value": [
         0
        ]
       }
      ]
     },
     "saved_object_attributes": {
      "embed": 1,
      "precision": 6
     }
    }
   },
   {
    "box": {
     "id": "obj-23",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 4,
     "patching_rect": [
      336.0,
      48.0,
      66.0,
      22.0
     ],
     "text": "coll chat @embed 1 @embed 1",
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "coll_data": {
      "count": 80,
      "data": [
       {
        "key": 0,
        "value": [
         42
        ]
       },
       {
        "key": 1,
        "value": [
         0
        ]
       },
       {
        "key": 2,
        "value": [
         42
        ]
       },
       {
        "key": 3,
        "value": [
         0
        ]
       },
       {
        "key": 4,
        "value": [
         42
        ]
       },
       {
        "key": 5,
        "value": [
         0
        ]
       },
       {
        "key": 6,
        "value": [
         42
        ]
       },
       {
        "key": 7,
        "value": [
         0
        ]
       },
       {
        "key": 8,
        "value": [
         42
        ]
       },
       {
        "key": 9,
        "value": [
         0
        ]
       },
       {
        "key": 10,
        "value": [
         42
        ]
       },
       {
        "key": 11,
        "value": [
         0
        ]
       },
       {
        "key": 12,
        "value": [
         42
        ]
       },
       {
        "key": 13,
        "value": [
         0
        ]
       },
       {
        "key": 14,
        "value": [
         42
        ]
       },
       {
        "key": 15,
        "value": [
         0
        ]
       },
       {
        "key": 16,
        "value": [
         42
        ]
       },
       {
        "key": 17,
        "value": [
         0
        ]
       },
       {
        "key": 18,
        "value": [
         42
        ]
       },
       {
        "key": 19,
        "value": [
         0
        ]
       },
       {
        "key": 20,
        "value": [
         42
        ]
       },
       {
        "key": 21,
        "value": [
         0
        ]
       },
       {
        "key": 22,
        "value": [
         42
        ]
       },
       {
        "key": 23,
        "value": [
         0
        ]
       },
       {
        "key": 24,
        "value": [
         42
        ]
       },
       {
        "key": 25,
        "value": [
         0
        ]
       },
       {
        "key": 26,
        "value": [
         42
        ]
       },
       {
        "key": 27,
        "value": [
         0
        ]
       },
       {
        "key": 28,
        "value": [
         42
        ]
       },
       {
        "key": 29,
        "value": [
         0
        ]
       },
       {
        "key": 30,
        "value": [
         42
        ]
       },
       {
        "key": 31,
        "value": [
         0
        ]
       },
       {
        "key": 32,
        "value": [
         0
        ]
       },
       {
        "key": 33,
        "value": [
         0
        ]
       },
       {
        "key": 34,
        "value": [
         42
        ]
       },
       {
        "key": 35,
        "value": [
         0
        ]
       },
       {
        "key": 36,
        "value": [
         0
        ]
       },
       {
        "key": 37,
        "value": [
         0
        ]
       },
       {
        "key": 38,
        "value": [
         42
        ]
       },
       {
        "key": 39,
        "value": [
         0
        ]
       },
       {
        "key": 40,
        "value": [
         0
        ]
       },
       {
        "key": 41,
        "value": [
         0
        ]
       },
       {
        "key": 42,
        "value": [
         42
        ]
       },
       {
        "key": 43,
        "value": [
         0
        ]
       },
       {
        "key": 44,
        "value": [
         0
        ]
       },
       {
        "key": 45,
        "value": [
         0
        ]
       },
       {
        "key": 46,
        "value": [
         42
        ]
       },
       {
        "key": 47,
        "value": [
         0
        ]
       },
       {
        "key": 48,
        "value": [
         42
        ]
       },
       {
        "key": 49,
        "value": [
         0
        ]
       },
       {
        "key": 50,
        "value": [
         42
        ]
       },
       {
        "key": 51,
        "value": [
         0
        ]
       },
       {
        "key": 52,
        "value": [
         42
        ]
       },
       {
        "key": 53,
        "value": [
         0
        ]
       },
       {
        "key": 54,
        "value": [
         42
        ]
       },
       {
        "key": 55,
        "value": [
         0
        ]
       },
       {
        "key": 56,
        "value": [
         42
        ]
       },
       {
        "key": 57,
        "value": [
         0
        ]
       },
       {
        "key": 58,
        "value": [
         42
        ]
       },
       {
        "key": 59,
        "value": [
         0
        ]
       },
       {
        "key": 60,
        "value": [
         42
        ]
       },
       {
        "key": 61,
        "value": [
         0
        ]
       },
       {
        "key": 62,
        "value": [
         42
        ]
       },
       {
        "key": 63,
        "value": [
         0
        ]
       },
       {
        "key": 64,
        "value": [
         42
        ]
       },
       {
        "key": 65,
        "value": [
         0
        ]
       },
       {
        "key": 66,
        "value": [
         42
        ]
       },
       {
        "key": 67,
        "value": [
         0
        ]
       },
       {
        "key": 68,
        "value": [
         42
        ]
       },
       {
        "key": 69,
        "value": [
         0
        ]
       },
       {
        "key": 70,
        "value": [
         42
        ]
       },
       {
        "key": 71,
        "value": [
         0
        ]
       },
       {
        "key": 72,
        "value": [
         42
        ]
       },
       {
        "key": 73,
        "value": [
         0
        ]
       },
       {
        "key": 74,
        "value": [
         42
        ]
       },
       {
        "key": 75,
        "value": [
         0
        ]
       },
       {
        "key": 76,
        "value": [
         42
        ]
       },
       {
        "key": 77,
        "value": [
         0
        ]
       },
       {
        "key": 78,
        "value": [
         42
        ]
       },
       {
        "key": 79,
        "value": [
         0
        ]
       }
      ]
     },
     "saved_object_attributes": {
      "embed": 1,
      "precision": 6
     }
    }
   },
   {
    "box": {
     "id": "obj-24",
     "maxclass": "newobj",
     "numinlets": 1,
     "numoutlets": 4,
     "patching_rect": [
      336.0,
      175.0,
      66.0,
      22.0
     ],
     "text": "coll ohat @embed 1 @embed 1",
     "outlettype": [
      "",
      "",
      "",
      ""
     ],
     "coll_data": {
      "count": 80,
      "data": [
       {
        "key": 0,
        "value": [
         0
        ]
       },
       {
        "key": 1,
        "value": [
         0
        ]
       },
       {
        "key": 2,
        "value": [
         0
        ]
       },
       {
        "key": 3,
        "value": [
         0
        ]
       },
       {
        "key": 4,
        "value": [
         0
        ]
       },
       {
        "key": 5,
        "value": [
         0
        ]
       },
       {
        "key": 6,
        "value": [
         0
        ]
       },
       {
        "key": 7,
        "value": [
         0
        ]
       },
       {
        "key": 8,
        "value": [
         0
        ]
       },
       {
        "key": 9,
        "value": [
         0
        ]
       },
       {
        "key": 10,
        "value": [
         0
        ]
       },
       {
        "key": 11,
        "value": [
         0
        ]
       },
       {
        "key": 12,
        "value": [
         0
        ]
       },
       {
        "key": 13,
        "value": [
         0
        ]
       },
       {
        "key": 14,
        "value": [
         0
        ]
       },
       {
        "key": 15,
        "value": [
         0
        ]
       },
       {
        "key": 16,
        "value": [
         0
        ]
       },
       {
        "key": 17,
        "value": [
         0
        ]
       },
       {
        "key": 18,
        "value": [
         0
        ]
       },
       {
        "key": 19,
        "value": [
         0
        ]
       },
       {
        "key": 20,
        "value": [
         0
        ]
       },
       {
        "key": 21,
        "value": [
         0
        ]
       },
       {
        "key": 22,
        "value": [
         0
        ]
       },
       {
        "key": 23,
        "value": [
         0
        ]
       },
       {
        "key": 24,
        "value": [
         0
        ]
       },
       {
        "key": 25,
        "value": [
         0
        ]
       },
       {
        "key": 26,
        "value": [
         0
        ]
       },
       {
        "key": 27,
        "value": [
         0
        ]
       },
       {
        "key": 28,
        "value": [
         0
        ]
       },
       {
        "key": 29,
        "value": [
         0
        ]
       },
       {
        "key": 30,
        "value": [
         46
        ]
       },
       {
        "key": 31,
        "value": [
         0
        ]
       },
       {
        "key": 32,
        "value": [
         0
        ]
       },
       {
        "key": 33,
        "value": [
         0
        ]
       },
       {
        "key": 34,
        "value": [
         0
        ]
       },
       {
        "key": 35,
        "value": [
         0
        ]
       },
       {
        "key": 36,
        "value": [
         0
        ]
       },
       {
        "key": 37,
        "value": [
         0
        ]
       },
       {
        "key": 38,
        "value": [
         0
        ]
       },
       {
        "key": 39,
        "value": [
         0
        ]
       },
       {
        "key": 40,
        "value": [
         0
        ]
       },
       {
        "key": 41,
        "value": [
         0
        ]
       },
       {
        "key": 42,
        "value": [
         0
        ]
       },
       {
        "key": 43,
        "value": [
         0
        ]
       },
       {
        "key": 44,
        "value": [
         0
        ]
       },
       {
        "key": 45,
        "value": [
         0
        ]
       },
       {
        "key": 46,
        "value": [
         0
        ]
       },
       {
        "key": 47,
        "value": [
         0
        ]
       },
       {
        "key": 48,
        "value": [
         0
        ]
       },
       {
        "key": 49,
        "value": [
         0
        ]
       },
       {
        "key": 50,
        "value": [
         0
        ]
       },
       {
        "key": 51,
        "value": [
         0
        ]
       },
       {
        "key": 52,
        "value": [
         0
        ]
       },
       {
        "key": 53,
        "value": [
         0
        ]
       },
       {
        "key": 54,
        "value": [
         0
        ]
       },
       {
        "key": 55,
        "value": [
         0
        ]
       },
       {
        "key": 56,
        "value": [
         0
        ]
       },
       {
        "key": 57,
        "value": [
         0
        ]
       },
       {
        "key": 58,
        "value": [
         0
        ]
       },
       {
        "key": 59,
        "value": [
         0
        ]
       },
       {
        "key": 60,
        "value": [
         0
        ]
       },
       {
        "key": 61,
        "value": [
         0
        ]
       },
       {
        "key": 62,
        "value": [
         0
        ]
       },
       {
        "key": 63,
        "value": [
         0
        ]
       },
       {
        "key": 64,
        "value": [
         0
        ]
       },
       {
        "key": 65,
        "value": [
         0
        ]
       },
       {
        "key": 66,
        "value": [
         0
        ]
       },
       {
        "key": 67,
        "value": [
         0
        ]
       },
       {
        "key": 68,
        "value": [
         0
        ]
       },
       {
        "key": 69,
        "value": [
         0
        ]
       },
       {
        "key": 70,
        "value": [
         0
        ]
       },
       {
        "key": 71,
        "value": [
         0
        ]
       },
       {
        "key": 72,
        "value": [
         0
        ]
       },
       {
        "key": 73,
        "value": [
         0
        ]
       },
       {
        "key": 74,
        "value": [
         0
        ]
       },
       {
        "key": 75,
        "value": [
         0
        ]
       },
       {
        "key": 76,
        "value": [
         0
        ]
       },
       {
        "key": 77,
        "value": [
         0
        ]
       },
       {
        "key": 78,
        "value": [
         46
        ]
       },
       {
        "key": 79,
        "value": [
         0
        ]
       }
      ]
     },
     "saved_object_attributes": {
      "embed": 1,
      "precision": 6
     }
    }
   },
   {
    "box": {
     "id": "obj-25",
     "maxclass": "comment",
     "numinlets": 1,
     "numoutlets": 0,
     "patching_rect": [
      10,
      560,
      680,
      18
     ],
     "text": "Nota de agente: corregido por Antigravity (Google DeepMind) con el modelo Gemini cargado en la sesion — compatibilidad Ableton Live 12 Standard."
    }
   }
  ],
  "lines": [
   {
    "patchline": {
     "source": [
      "obj-11",
      0
     ],
     "destination": [
      "obj-20",
      0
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
      "obj-13",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-2",
      0
     ],
     "destination": [
      "obj-14",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-14",
      0
     ],
     "destination": [
      "obj-15",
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
      "obj-15",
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
      "obj-21",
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
      "obj-16",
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
      "obj-22",
      0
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
      "obj-16",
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
      "obj-23",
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
      "obj-16",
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
      "obj-16",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-16",
      1
     ],
     "destination": [
      "obj-17",
      0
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
      "obj-17",
      1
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
      "obj-17",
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
      "obj-18",
      0
     ],
     "order": 0
    }
   },
   {
    "patchline": {
     "source": [
      "obj-17",
      1
     ],
     "destination": [
      "obj-18",
      1
     ],
     "order": 1
    }
   },
   {
    "patchline": {
     "source": [
      "obj-18",
      0
     ],
     "destination": [
      "obj-19",
      0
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
      "obj-20",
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
   "creationdate": 3879687367,
   "modificationdate": 3879687367,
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
   "amxdtype": 1835887981,
   "readonly": 0,
   "devpathtype": 0,
   "devpath": ".",
   "sortmode": 0,
   "viewmode": 0,
   "includepackages": 0
  }
 }
}