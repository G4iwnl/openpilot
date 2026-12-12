"""Live DM and Carrot Vision settings, including the G4 DisableDM modes."""
import os


def experimental_mode(params):
  return params.get_int("DriverMonitoringMode") == 1


def dm_setting_enabled(params):
  return params.get_int("DisableDM") == 0 and params.get_bool("DriverMonitoringEnabled")


def carrot_vision_enabled(params):
  legacy_vision = params.get_int("DisableDM") == 2 and params.get_int("ClusterHud") != 1
  return legacy_vision or params.get_bool("CarrotVisionEnabled")


def configure_monitoring(params, environ=None):
  env = os.environ if environ is None else environ
  if params.get("DriverMonitoringMode") is None:
    if params.get("CarrotVisionEnabled") is None:
      params.put_bool("CarrotVisionEnabled", False)
    params.put_int("DriverMonitoringMode", 0)
  env.pop("CARROT_DM_MODE", None)  # Retired startup latch must not override live Params.
