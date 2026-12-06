# Cosmetic assets and store design

## Terminology
SKU: purchasable item identifier. Entitlement: server-owned right to use an item. Preview: non-owning presentation. Rarity: catalog classification. Equip slot: compatible customization location.

## Production standards
Keep cosmetics mechanically neutral. Show actual appearance, ownership, compatible characters and total price clearly. Preserve silhouette and team markers. Avoid misleading rarity or false scarcity.

## Implementation patterns
Separate catalog, entitlement and equipped loadout models. Verify purchase receipts on the backend; apply idempotent fulfillment keyed by transaction. Never grant ownership from a client preview.

## Anti-patterns
Preview state persisting as ownership; buying unavailable variants; non-idempotent retry; premium effects covering telegraphs.

## Practical example
A weapon skin preview runs the same stance and lighting as gameplay, shows both team palettes, and leaves authoritative weapon data unchanged.

## Automated validation
Test cancel, retry, duplicate receipt, refund, offline resume, incompatible equip, missing art and already-owned items in a sandbox.

## Visual quality gates
Compare store render to in-game appearance; inspect legibility, pricing and equipped silhouette at game zoom.

## Measurable acceptance
Zero duplicate grants in retry tests; cosmetics do not change sim hashes; all catalog items have licensed editable sources and verified runtime previews.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
