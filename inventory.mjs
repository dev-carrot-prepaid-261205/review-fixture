export function availableUnits(items) {
  let total = 0;
  for (const { onHand, reserved } of items) {
    total += Math.max(0, onHand - reserved);
  }
  return total;
}
