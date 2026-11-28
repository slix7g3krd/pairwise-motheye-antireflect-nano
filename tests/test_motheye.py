import pytest
import graphics.motheye as mod

CASES = [
    ("moth_pillar_spacing_wave", (1,)),
    ("moth_brdf_lobe_integrate", (1,)),
    ("moth_normal_map_mip", (1,)),
    ("moth_ao_bake_async", (1,)),
    ("moth_pillar_lod_popping", (1,)),
    ("moth_spectral_energy_conserve", (1,)),
    ("load_motheye", (1,)),
    ("build_pillars", (1,)),
    ("shade_motheye", (1,)),
    ("present_motheye", (1,)),
    ("validate_motheye", (1,)),
    ("metrics_motheye", (1,)),
    ("audit_motheye", (1,)),
    ("fallback_motheye", (1,)),
    ("determinism_motheye", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
