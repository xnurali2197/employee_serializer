class EmployeeSerializer(serializers.ModelSerializer):
    yearly_salary = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ['id', 'name', 'salary', 'yearly_salary']

    def get_yearly_salary(self, obj):
        return obj.salary * 12
