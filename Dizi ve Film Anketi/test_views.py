from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from anketler.models import Poll

class CreatePollViewTests(TestCase):
    def test_create_poll_success(self):
        print("Testing Create Poll...")
        user = User.objects.create_user('testuser', 'test@test.com', 'testpass')
        self.client.login(username='testuser', password='testpass')
        
        resp = self.client.post(reverse('anketler:create_poll'), {
            'title': 'Test Yeni Anket',
            'q_0_text': 'Yeni Soru 1?',
            'q_0_c_0': 'Cevap 1',
            'q_0_c_1': 'Cevap 2',
            'q_1_text': 'Yeni Soru 2?',
            'q_1_c_0': 'Cevap A',
            'q_1_c_1': 'Cevap B'
        })
        
        self.assertEqual(resp.status_code, 302, f"Create poll failed to redirect with status {resp.status_code}")
        
        new_poll = Poll.objects.get(title='Test Yeni Anket')
        self.assertEqual(new_poll.question_set.count(), 2, "Questions not created correctly")
        
        q1 = new_poll.question_set.first()
        self.assertEqual(q1.choice_set.count(), 2, "Choices not created correctly")
        print("All tests passed successfully!")

