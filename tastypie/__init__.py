from __future__ import unicode_literals


__author__ = 'Daniel Lindsley & the Tastypie core team'

# This variable should include the Django-tastypie version number (indexes 0,1,2) and the Grok version number for our fork (from index 3).
# This is required so that we have a distinct version number for each internal Grok version of Django-tastypie, so pip knows to update tastypie when running the app repo.
VERSION = (0, 14, 2, '-grokfork-0.1')

__short_version__ = '.'.join(map(str, VERSION[0:2]))
__version__ = ''.join(['.'.join(map(str, VERSION[0:3])), ''.join(VERSION[3:])])
