from osdagbridge.core.bridge_types.plate_girder.defaults import (
    _update_typical_section_defaults,
    _update_loading_tab_defaults,
    _update_support_conditions_defaults,
    _update_design_options_defaults,
    _update_design_options_cont_defaults,
)
from osdagbridge.core.utils.common import (
    KEY_TS_DECK_THICKNESS,
    KEY_CB_POST_SPACING,
    KEY_TL_THERMAL_COEFF_RCC,
    KEY_PL_SELF_WEIGHT_FACTOR,
    KEY_SC_LEFT_SUPPORT,
    KEY_SC_RIGHT_SUPPORT,
    KEY_DS_CONSTRUCTION_STAGE,
    KEY_DS_REINF_MATERIAL,
    KEY_DO_GAMMA_M0,
    KEY_DO_LOAD_CYCLES,
)


def test_defaults_fill_missing_but_keep_custom_values():
    d = {
        KEY_TS_DECK_THICKNESS: 300.0,
        KEY_TL_THERMAL_COEFF_RCC: "9.5e-6",
        KEY_SC_LEFT_SUPPORT: "Fixed",
        KEY_DS_REINF_MATERIAL: "Fe 415",
        KEY_DO_GAMMA_M0: "1.05",
        KEY_DO_LOAD_CYCLES: "500000",
    }
    _update_typical_section_defaults(d)
    assert d[KEY_TS_DECK_THICKNESS] == 300.0
    assert d[KEY_CB_POST_SPACING] == 2

    _update_loading_tab_defaults(d)
    assert d[KEY_TL_THERMAL_COEFF_RCC] == "9.5e-6"
    assert d[KEY_PL_SELF_WEIGHT_FACTOR] == "1.00"

    _update_support_conditions_defaults(d)
    assert d[KEY_SC_LEFT_SUPPORT] == "Fixed"
    assert d[KEY_SC_RIGHT_SUPPORT] == "Roller"

    _update_design_options_defaults(d)
    assert d[KEY_DS_REINF_MATERIAL] == "Fe 415"
    assert d[KEY_DS_CONSTRUCTION_STAGE] == "Yes"

    _update_design_options_cont_defaults(d)
    assert d[KEY_DO_GAMMA_M0] == "1.05"
    assert d[KEY_DO_LOAD_CYCLES] == "500000"
