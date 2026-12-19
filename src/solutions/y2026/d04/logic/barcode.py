def min_instructions(barcode: str) -> int:
    for period in range(1, len(barcode) + 1):
        periodic = True
        for i in range(period):
            character_set = {
                barcode[j] for j in range(i, len(barcode), period)
            }
            character_set.discard("?")
            if len(character_set) > 1:
                periodic = False
                break
        if periodic:
            return period

    return len(barcode)
