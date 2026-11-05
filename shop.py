def LearningAcademy(strength, counter):
    """Ökar spelarens styrka och träningsräknare."""
    counter += 1

    if strength < 50:
        strength += 15

    return strength, counter