"""Money helpers. Amounts are whole paise; rupees appear only on the page."""


def rupees(paise):
    """Show paise as rupees with Indian digit grouping: 4800 is '₹48', 123450 is '₹1,234.50'."""
    sign = "-" if paise < 0 else ""
    whole, fraction = divmod(abs(paise), 100)
    digits = str(whole)
    if len(digits) > 3:
        head, tail = digits[:-3], digits[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        groups.insert(0, head)
        digits = ",".join(groups) + "," + tail
    return f"{sign}₹{digits}" + (f".{fraction:02d}" if fraction else "")
