from dfos.sensing.physics import RayleighParams, SensingPhysics


def test_rayleigh_shift():
    p = RayleighParams(1.2)
    assert SensingPhysics.rayleigh_shift(100.0, p) == 120.0