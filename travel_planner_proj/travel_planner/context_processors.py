"""Global context processors available to every template in the project."""


def site_metadata(request):
    """Inject site-wide constants (name, tagline) into every template."""
    return {
        'SITE_NAME': 'Travel Planner',
        'SITE_TAGLINE': 'Plan smarter. Travel farther.',
    }
