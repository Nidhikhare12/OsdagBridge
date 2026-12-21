from osdagbridge.core.bridge_types.plate_girder.plategirderbridge import (
    format_torsion_constant,
)


def test_small_rolled_torsion_constant_is_not_rounded_to_zero():
    assert format_torsion_constant(0.000001234) == "1.234e-06"
    assert format_torsion_constant(0.000012) == "0.000012"


def test_design_summary_uses_correct_torsion_unit():
    import inspect
    import osdagbridge.core.bridge_types.plate_girder.plategirderbridge as module
    source = inspect.getsource(module.PlateGirderBridge)
    assert "format_torsion_constant(v(KEY_MP_GIRDER_TORSION_CONSTANT_IT))" in source
    assert "I_t (J)" in source and "m^4" in source
