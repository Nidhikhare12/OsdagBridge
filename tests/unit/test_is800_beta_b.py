from osdagbridge.core.utils.codes.is800_common_compat import (
    KEY_DISP_SUPPORT1,
)
from osdagbridge.core.utils.codes.is800_2007 import IS800_2007


def test_semi_compact_and_slender_use_elastic_modulus_ratio():
    kwargs = dict(Zp=1000.0, Ze=800.0, fy=250.0, gamma_mo=1.1, support=KEY_DISP_SUPPORT1)
    # Plastic/Compact use the full plastic moment, normalised over section-class case.
    plastic = IS800_2007.cl_8_2_1_2_design_bending_strength("Plastic", **kwargs)
    compact_lower = IS800_2007.cl_8_2_1_2_design_bending_strength("compact", **kwargs)
    assert plastic == compact_lower
    # Simply-supported capping limits plastic/compact to 1.2 * Ze * fy / gamma_mo.
    assert round(plastic, 6) == round(1.2 * 800.0 * 250.0 / 1.1, 6)

    # Semi-compact and slender reduce Md by Ze/Zp; previously the truthy string
    # literal made beta_b 1.0 for every class.
    for name in ("Semi-Compact", "semi-compact", "Slender", "slender"):
        md = IS800_2007.cl_8_2_1_2_design_bending_strength(name, **kwargs)
        expected = 0.8 * 1000.0 * 250.0 / 1.1
        assert round(md, 6) == round(expected, 6)
