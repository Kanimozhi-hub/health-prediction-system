from rest_framework import serializers
from datetime import date

from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = "__all__"

    def validate_dob(self, value):

        if value > date.today():

            raise serializers.ValidationError(
                "Date of Birth cannot be future date."
            )

        return value

    def validate_glucose(self, value):

        if value < 0:

            raise serializers.ValidationError(
                "Glucose must be positive."
            )

        return value

    def validate_haemoglobin(self, value):

        if value < 0:

            raise serializers.ValidationError(
                "Haemoglobin must be positive."
            )

        return value

    def validate_cholesterol(self, value):

        if value < 0:

            raise serializers.ValidationError(
                "Cholesterol must be positive."
            )

        return value