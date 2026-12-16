from .perimission import IsStaffPermission


class StaffEditorPermissionsMixin():
    permission_classes = [IsStaffPermission]