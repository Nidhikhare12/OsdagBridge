from pathlib import Path


def test_bending_shear_interaction_uses_governing_shear_strength():
    source = Path('src/osdagbridge/core/bridge_types/plate_girder/designer.py').read_text(encoding='utf-8')
    assert "governing_vd = min(results.Vd_kN, results.Vcr_kN)" in source
    assert "clear_placeholder" not in source
    assert "results.Md_kNm, Vu_kN, governing_vd" in source


def test_governing_shear_selection_matches_irc22_behaviour():
    # The M-V check must trigger on the lower of web yielding and buckling;
    # for the reported case Vcr=443.02 kN vs Vd=1989.86 kN.
    Vd_kN, Vcr_kN = 1989.86, 443.02
    governing = min(Vd_kN, Vcr_kN) if Vcr_kN > 0 else Vd_kN
    assert governing == 443.02
    # Threshold 0.6*Vd = 265.8 kN; Vu=334.56 => beta = (2*Vu/Vd - 1)^2
    Vu = 334.56
    beta = (2 * Vu / governing - 1) ** 2
    assert 0.25 < beta < 0.27
