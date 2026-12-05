# phaser adapter

Type: procedural guide; native exporter not bundled.

Detection: package.json phaser dependency and configured build scripts.

Considerations: Respect scene lifecycle, texture keys, atlas frame names/origin, pixelArt filtering and animation definitions. Scene shutdown must release timers/sounds/effects.

Validation: Use existing package-manager lock and scripts; capture actual browser canvas at target sizes and inspect console/network failures. GDS atlas rects must be converted to the project loader format.
