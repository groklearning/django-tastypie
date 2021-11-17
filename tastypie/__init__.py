from __future__ import unicode_literals


__author__ = 'Daniel Lindsley & the Tastypie core team'

# This variable should include the Django-tastypie version number (indexes 0,1,2) and the Grok version for our fork (from index 3).
# This is required so that we have a distinct version number for each internal Grok version of Django-tastypie, so pip knows to update tastypie when running the app repo.
# We need the format to ensure that __version__ forms a local version identifier: https://www.python.org/dev/peps/pep-0440/#local-version-identifiers
VERSION = (0, 14, 2, '+grokfork.0.1')

__short_version__ = '.'.join(map(str, VERSION[0:2]))
__version__ = ''.join(['.'.join(map(str, VERSION[0:3])), ''.join(VERSION[3:])])
