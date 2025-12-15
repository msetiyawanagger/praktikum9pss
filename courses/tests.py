# courses/tests.py

from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.models import User
from .models import Course, Assignment # Import model yang akan diuji

class AssignmentModelTest(TestCase):
    """Menguji fungsionalitas Custom Manager pada model Assignment."""

    def setUp(self):
        # 1. Siapkan user dummy (instructor)
        self.user = User.objects.create_user(username='test_inst', password='password')
        
        # 2. Siapkan course untuk relasi
        self.course = Course.objects.create(title="Test Course", instructor=self.user, description="Dummy")
        
        # 3. Tugas yang sudah overdue (sudah lewat)
        Assignment.objects.create(
            course=self.course,
            title="Tugas Lama (Overdue)",
            deadline=timezone.now() - timedelta(days=5) 
        )
        
        # 4. Tugas yang masih aktif (akan datang)
        self.active_assignment = Assignment.objects.create(
            course=self.course,
            title="Tugas Aktif",
            deadline=timezone.now() + timedelta(days=5)
        )

    def test_active_assignment_manager_works(self):
        """Memastikan active_assignments hanya mengambil tugas yang belum terlampaui deadline-nya."""
        
        # Panggil custom queryset: Assignment.objects.active_assignments()
        active_assignments = Assignment.objects.active_assignments()
        
        # Verifikasi 1: Harus ada 1 tugas aktif (bukan 2)
        self.assertEqual(active_assignments.count(), 1, "Hanya 1 tugas yang seharusnya aktif.")
        
        # Verifikasi 2: Tugas yang diambil adalah Tugas Aktif
        self.assertEqual(active_assignments.first().title, "Tugas Aktif", "Manager mengambil tugas yang salah.")

# Tambahan: Pastikan Anda menambahkan fields description pada Course.objects.create di setUp
# sesuai dengan definisi model Course Anda.