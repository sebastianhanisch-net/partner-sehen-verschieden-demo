import psv_constants as C
import psv_presets as P


def test_jedes_preset_setzt_bekannte_schluessel_mit_erlaubten_werten():
    for name, preset in C.PRESETS.items():
        assert set(preset) == set(P.PRESET_KEYS), name
        for key, wert in preset.items():
            assert wert in P.SETTING_SPECS[P.PRESET_KEYS[key]].wahl, (name, key, wert)


def test_url_parameter_sind_eindeutig():
    namen = [s.url_param for s in P.SETTING_SPECS.values()]
    assert len(namen) == len(set(namen))
