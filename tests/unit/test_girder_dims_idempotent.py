from osdagbridge.core.bridge_types.plate_girder.plategirderbridge import PlateGirderBridge
from osdagbridge.core.utils.common import (
    KEY_DESIGN_MODE,
    KEY_MP_GIRDER_DEPTH,
    KEY_MP_GIRDER_WEB_DEPTH,
    KEY_MP_GIRDER_TOP_FLANGE_WIDTH,
    KEY_MP_GIRDER_TOP_FLANGE_THICKNESS,
    KEY_MP_GIRDER_WEB_THICKNESS,
    KEY_TS_NO_OF_GIRDERS,
)


def test_conversion_is_idempotent_and_handles_thin_plates():
    bridge = PlateGirderBridge.__new__(PlateGirderBridge)
    bridge.input_dict = {
        KEY_DESIGN_MODE: 'Custom',
        KEY_TS_NO_OF_GIRDERS: 2,
        KEY_MP_GIRDER_DEPTH: 1800.0,
        f"{KEY_MP_GIRDER_DEPTH}.G1.M1": 1800.0,
        f"{KEY_MP_GIRDER_DEPTH}.G2.M1": 1900.0,
        KEY_MP_GIRDER_WEB_DEPTH: 1700.0,
        f"{KEY_MP_GIRDER_WEB_DEPTH}.G1.M1": 1700.0,
        KEY_MP_GIRDER_TOP_FLANGE_WIDTH: 300.0,
        f"{KEY_MP_GIRDER_TOP_FLANGE_WIDTH}.G1.M1": 300.0,
        KEY_MP_GIRDER_TOP_FLANGE_THICKNESS: 12.0,
        f"{KEY_MP_GIRDER_TOP_FLANGE_THICKNESS}.G1.M1": 12.0,
        KEY_MP_GIRDER_WEB_THICKNESS: 8.0,
        f"{KEY_MP_GIRDER_WEB_THICKNESS}.G1.M1": 8.0,
    }
    bridge._convert_girder_dims_mm_to_m()
    d = bridge.input_dict
    assert d[KEY_MP_GIRDER_DEPTH] == 1.8
    assert d[f"{KEY_MP_GIRDER_DEPTH}.G2.M1"] == 1.9
    assert d[KEY_MP_GIRDER_WEB_DEPTH] == 1.7
    assert d[KEY_MP_GIRDER_TOP_FLANGE_WIDTH] == 0.3
    assert d[KEY_MP_GIRDER_TOP_FLANGE_THICKNESS] == 0.012
    assert d[KEY_MP_GIRDER_WEB_THICKNESS] == 0.008

    # A second run must not divide already-converted metres again.
    bridge._convert_girder_dims_mm_to_m()
    assert d[KEY_MP_GIRDER_DEPTH] == 1.8
    assert d[f"{KEY_MP_GIRDER_DEPTH}.G2.M1"] == 1.9
    assert d[KEY_MP_GIRDER_TOP_FLANGE_THICKNESS] == 0.012
    assert d[KEY_MP_GIRDER_WEB_THICKNESS] == 0.008
