import unittest
from xml.etree import ElementTree as ET

from mockobo import prepare_submission


class SubmissionTests(unittest.TestCase):
    def test_form_uuid_is_shared_but_instance_ids_are_unique(self):
        asset = {
            'uid': 'example',
            'deployment__uuid': 'c672e397-e042-455a-a843-a4c560268eab',
            'deployed_versions': {
                'count': 1,
                'results': [{'uid': 'v1', 'date_deployed': '2024-01-01T00:00:00Z'}],
            },
            'content': {'survey': []},
        }
        instance_ids = set()
        for _ in range(2):
            xml, submission_uuid = prepare_submission(asset)
            root = ET.fromstring(xml)
            self.assertEqual(root.findtext('formhub/uuid'), asset['deployment__uuid'])
            self.assertEqual(root.findtext('__version__'), 'v1')
            instance_id = root.findtext('meta/instanceID')
            self.assertEqual(instance_id, f'uuid:{submission_uuid}')
            instance_ids.add(instance_id)

        self.assertEqual(len(instance_ids), 2)
