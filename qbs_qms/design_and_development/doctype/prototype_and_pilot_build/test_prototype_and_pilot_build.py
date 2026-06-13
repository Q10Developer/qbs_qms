# Copyright (c) 2026, ISO 9001 Quality Management System built on QBS and Contributors
# See license.txt

# import frappe
from frappe.tests import IntegrationTestCase


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestPrototypeandPilotBuild(IntegrationTestCase):
	"""
	Integration tests for PrototypeandPilotBuild.
	Use this class for testing interactions between multiple components.
	"""

	pass
