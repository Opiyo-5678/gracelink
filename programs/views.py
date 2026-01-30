from django.shortcuts import render, get_object_or_404
from .models import Program


def programs_list(request):
    """List all programs"""
    programs = Program.objects.filter(is_active=True)
    
    program_type = request.GET.get('type')
    if program_type:
        programs = programs.filter(program_type=program_type)
    
    context = {
        'programs': programs,
    }
    return render(request, 'programs/programs_list.html', context)


def program_detail(request, pk):
    """Individual program detail"""
    program = get_object_or_404(Program, pk=pk, is_active=True)
    activities = program.activities.filter(is_active=True)
    
    context = {
        'program': program,
        'activities': activities,
    }
    return render(request, 'programs/program_detail.html', context)
