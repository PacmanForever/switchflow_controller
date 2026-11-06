# Changelog

## 0.4.16

- Update installation instructions for the Home Assistant Marketplace.

## 0.4.15

- Apply the startup grace period for unavailable configured entities whenever a controller runtime starts, including when Home Assistant is already running.

## 0.4.14

- Document installation from the HACS default catalog, with custom repository and manual installation alternatives.

## 0.4.13

- Deduplicate unavailable-entity Repairs issues shared by multiple controllers and clear them automatically when the entity recovers.

## 0.4.12

- Use the shared fixed alarm-light duration for eligible armed motion and opening events, independently of motion notifications. New events restart one timer per controller, and expiry turns off managed lights even while detectors remain active.
- Ignore the armed-alarm response if the configured alarm delay timer is missing, unavailable, unknown, or not idle.
- Add translations for the alternate controller reconfiguration success reason.
- Raise the minimum supported Home Assistant version to 2025.3.0 for config subentry support.

## 0.4.11

- Ensure motion and presence alarm notifications require an active detector, an armed alarm, and the notification option to be enabled. Opening notifications are unchanged.

## 0.4.10

- Fixed repeated motion or presence detection in night mode so an already-on night light does not turn on the main light.
- Added regression coverage for repeated detection while the night light is active.

## 0.4.9

- Added direct alarm notifications to Home Assistant `notify.*` entities while preserving the existing script-based notification path and its additional script fields.
- Updated the alarm notification selector to accept either a script or a notify entity.

## 0.4.8

- Clarified the repository documentation for HACS default inclusion, including the correct unit and component workflow files.
- Added a dedicated HACS default submission handoff note and aligned the release checklist with the real GitHub release requirement.

## 0.4.7

- Refreshed the integration brand assets with a clearer switch-focused icon for both the local `brand/` directory and the legacy Home Assistant Brands compatibility path.
- Added high-DPI 512x512 icon and logo variants so the integration ships the full square asset set expected by modern Home Assistant surfaces.

## 0.4.6

- Classified SwitchFlow Controller as a service integration so it appears in Home Assistant's Add integration dialog on new installations.

## 0.4.5

- Refined the controller setup flow: delayed shutoff is the first timing field, and the motion/presence and opening-detection steps have clearer titles.
- Updated the controller UI to consistently use sensor terminology across English, Catalan, and Spanish.
- Clarified that either the main or night switch/light can turn off the two configured linked entities.

## 0.4.4

- Updated alarm messages to use the Home Assistant area of the configured main switch/light, including areas inherited through the light's device. The controller name remains the fallback when no area is configured.
- Refined the visible event messages to `Motion or presence detected` and `Window or door opened`.
- Updated the alarm notification documentation and regression coverage.

## 0.4.3

- Made alarm notification messages identify their source: motion or presence events report `motion detected`, while window and door events report `window or door opened`.
- Kept the existing `controller_name` and `trigger_entity_id` script fields unchanged for compatibility.
- Documented the alarm notification payload and added regression coverage for both event messages.

## 0.4.2

- Fixed alarm-driven motion activation so a main light it turns on is switched off after the shared `opening_alarm_light_duration`, matching the armed window and door response. Normal motion activation continues to use the controller-specific `wait_time`.
- Added regression coverage for both alarm-driven and normal motion timer behavior.

## 0.4.1

- Added a concise explanation to the Windows and doors controller step so users know that an armed opening sends a notification and can turn on the main switch/light.
- Clarified the Catalan opening-sensor labels.
- Filtered the Windows and doors selectors to binary sensors with opening-related device classes: door, window, garage door, gate, and opening.

## 0.4.0

- Split controller creation and editing into clear **Switches and lights**, **Motion and presence**, and **Windows and doors** steps, including all English, Catalan, and Spanish translations.
- Added two optional window/door opening sensors per controller and a shared opening-alarm light duration that defaults to one minute.
- Added an armed-opening response: each `off` to `on` opening transition sends the configured alarm notification; when the main entity is off, it is turned on for the configured opening duration without interfering with the normal motion/presence timer.
- Added ownership-aware opening timers so an opening restarts only its own light timer and never turns off a light that was already on manually or through motion handling.
- Added the option to derive a controller name from its night entity, with duplicate-name validation limited to the entity selected as that controller's name source.
- Changed the default motion shutoff delay to one hour and clarified the numeric lux threshold, activation, detector-clear, and alarm-notification configuration labels.
- Updated the integration-page metadata so Home Assistant shows the controller action instead of a redundant base-entry action.

## 0.3.9

- Switched the illuminance threshold from an entity-based selector to a numeric lux value while keeping legacy values compatible.
- Updated the controller defaults so activation and shutdown behavior are less aggressive by default, and set the default shutoff delay to one hour.
- Refined the activation, reset, and alarm-notification labels in the config flow and translations for clearer Home Assistant UI wording.
- Reordered the alarm-notification option beneath the second detector field for a more consistent form layout.

## 0.3.8

- Aligned the README controller examples and detector wording with the real config keys and current motion/presence behavior.
- Clarified the alarm notification script label across the base strings, Catalan, English, and Spanish translations to match the actual `message`, `controller_name`, and `trigger_entity_id` payload.
- Added explicit regression coverage to verify that alarm notification scripts receive the `message` field.

## 0.3.7

- Removed the extra add/edit controller form descriptions so those controller forms show only their titles and fields.
- Clarified the shared global smart-mode and alarm-notification-script labels across the base strings, Catalan, English, and Spanish translations.
- Reordered the README language list to show English, Spanish, and Catalan.

## 0.3.6

- Skipped `turn_on` and `turn_off` service calls for configured entities that are missing or currently unavailable, avoiding Home Assistant target warnings for stale or temporarily unavailable lights and switches.
- Added unit and runtime regression coverage for both the normal available-entity path and the unavailable-entity skip path.

## 0.3.5

- Reordered the controller form so `turn_off_when_presence_clears` appears directly below `activate_on_detection`.
- Refined the controller and global settings wording across the base strings, Catalan, English, and Spanish translations for clearer Home Assistant UI labels.
- Corrected the Catalan controller validation messages to use `el llum` consistently.

## 0.3.4

- Added a short startup grace window before reporting configured entities as unavailable, reducing false warnings for detectors that restore a few seconds after Home Assistant reaches `running`.
- Added regression coverage for the post-startup unavailable-warning grace path.

## 0.3.3

- Added a full Spanish translation for the integration UI.
- Refined Catalan controller wording to use `controlador/controladors` consistently in the visible UI.

## 0.3.2

- Fixed detector-driven delayed shutoff so active presence or motion while a controlled entity is already on refreshes the timer instead of allowing an unexpected turn-off when `turn_off_when_presence_clears` is disabled.
- Added regression coverage for the detector timer refresh path and the `timedelta` wait-time normalizer branch.

## 0.3.1

- Stopped controller automation completely while `smart_mode_entity` is off, so manual light changes no longer restart timers or cause automatic shutoff until smart mode is enabled again.

## 0.3.0

- Renamed the Home Assistant integration domain and package from `switch_manager` to `switchflow_controller` so the repository name, manifest domain, services, and install path are aligned.
- Updated tests, scripts, coverage configuration, and release documentation to use `custom_components/switchflow_controller` consistently.
- Kept one-time compatibility for legacy controller storage by reading the old `switch_manager.controllers` storage key and saving it back under the new domain key.
- This release is a breaking change for existing Home Assistant installations because old `switch_manager.*` services and config entries do not automatically migrate to the new integration domain.

## 0.2.0

- Rebranded the integration to `SwitchFlow Controller` to avoid Home Assistant and HACS branding collisions with another `Switch Manager` integration.
- Marked the integration as a single config entry so Home Assistant no longer offers duplicate main-entry creation while controller subentries remain available.
- Added Catalan translations for the config flow and controller subentry flow so Home Assistant no longer shows raw translation keys in Catalan UI sessions.
- Updated repository metadata and documentation for the renamed `PacmanForever/switchflow_controller` repository.

## 0.1.9

- Serialized each controller timer lifecycle so concurrent restart/cancel paths cannot leave orphaned timer tasks behind.
- Reloaded only the controller runtimes affected by a controller-level configuration change instead of restarting all controllers together.
- Prevented controller ownership conflicts for main and night entities while still allowing explicit `turn_off_entity_1` and `turn_off_entity_2` cross-controller targets.

## 0.1.8

- Fixed the Home Assistant form defaults so clearing optional global and controller entity selectors no longer repopulates old values when the form is reopened.
- Preserved explicitly saved empty global settings instead of falling back to the original config-entry data.
- Rejected controller configurations where the main and night entities are the same.

## 0.1.7

- Fixed the outdated config-flow helper unit test so the release and CI suites match the new duration-based `wait_time` selector.

## 0.1.6

- Replaced the controller turn-off delay field with a Home Assistant duration selector shown as `hh:mm:ss` while keeping stored values compatible in seconds.
- Fixed controller reconfiguration so clearing optional entity selectors persists the removal instead of restoring old values on the next edit.
- Suppressed false unavailable warnings for optional night entities so fallback behavior stays silent instead of creating a Repairs issue.
- Added regression coverage for clearing optional global settings and controller optional entities through the config flows.

## 0.1.5

- Blocked creating or reconfiguring multiple controllers that use the same main switch/light.
- Fixed delayed shutoff so controllers without detectors still turn off after the configured delay and active detectors keep extending the timer until they clear.
- Resumed the shutdown timer when a controlled light is already on during runtime startup.
- Avoided false unavailable warnings caused by the startup-only timer probe before entities are fully loaded.

## 0.1.4

- Synchronized controller shutoff so turning off either the main or night entity also turns off the other one and cancels the timer.
- Refined controller form wording to better describe detector-clear behavior relative to the configured delay.
- Fixed the controller reconfigure success dialog so it shows a proper translated message instead of a raw translation key.

## 0.1.3

- Avoided false configured-entity unavailable warnings during Home Assistant startup by deferring eager validation until the core is fully running.
- Cleared stale configured-entity warnings for each controller when its runtime starts so old startup warnings do not linger after reloads.

## 0.1.2

- Migrated controllers from storage-backed records to Home Assistant config subentries so they appear directly under the integration page.
- Added one-time migration from legacy controller storage into subentries during setup.
- Simplified integration options to global settings only and moved controller add/edit flows into subentry creation and reconfiguration.
- Made manual main-entity activation restart the shutdown timer and made timer expiry extend itself while a detector remains active.
- Clarified the controller UI so detector-clear shutdown behavior is explicit relative to the configured delay.

## 0.1.1

- Allowed `smart mode` and `night mode` global helpers to use either `binary_sensor` or `input_boolean` entities.
- Refined controller and global settings UI wording and ordering.
- Removed the unused controller `Area` field from the visible options flow.
- Reorganized GitHub Actions into separate unit, component, daily compatibility, HACS validation, and HA validation workflows.
- Raised automated test coverage to exceed the enforced `95%` minimum.

## 0.1.0

- Added the initial Home Assistant custom integration scaffold for `switchflow_controller`.
- Added config entry setup, global configuration flow, and storage-backed controller management.
- Added runtime controller handling for main entity activation, night-mode fallback, alarm notifications, illuminance gating, and delayed shutoff.
- Added warning-level Repairs issues for configured-but-unavailable entities.
- Added the initial manual service surface: enable, disable, reset timer, force on, and force off.
- Added unit and component tests for models, services, issues, config flow, controller runtime, alarm path, illuminance gating, and delayed shutoff behavior.
- Added GitHub Actions scaffolding for tests, HACS validation, and Hassfest validation.