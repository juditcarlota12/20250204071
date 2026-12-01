from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404

from .models import Profile, Education, Skill, Project, Experience, ContactMessage
from .forms import ProfileForm, EducationForm, SkillForm, ProjectForm, ExperienceForm

staff_required = user_passes_test(
    lambda u: u.is_active and u.is_staff, login_url='/admin/login/'
)

SECTIONS = {
    'education': {
        'model': Education, 'form': EducationForm,
        'title': 'Edukasaun', 'icon': 'bi-mortarboard-fill',
        'columns': [('institution', 'Instituisaun'), ('level', 'Nivel'),
                    ('start_year', 'Hahú'), ('end_year', 'Remata')],
    },
    'skills': {
        'model': Skill, 'form': SkillForm,
        'title': 'Skills', 'icon': 'bi-lightning-charge-fill',
        'columns': [('name', 'Naran'), ('level', 'Nivel (%)')],
    },
    'projects': {
        'model': Project, 'form': ProjectForm,
        'title': 'Projetu', 'icon': 'bi-kanban-fill',
        'columns': [('title', 'Títulu'), ('technologies', 'Teknolojia'), ('link', 'Link')],
    },
    'experience': {
        'model': Experience, 'form': ExperienceForm,
        'title': 'Esperiénsia', 'icon': 'bi-briefcase-fill',
        'columns': [('company', 'Empresa'), ('position', 'Kargu'),
                    ('start_date', 'Hahú'), ('end_date', 'Remata')],
    },
}


def get_cfg(section):
    cfg = SECTIONS.get(section)
    if not cfg:
        raise Http404
    return cfg


def base_ctx(active):
    return {
        'sections': SECTIONS,
        'active': active,
        'unread_count': ContactMessage.objects.filter(is_read=False).count(),
    }


# ---------------- REZUMU ----------------
@staff_required
def overview(request):
    ctx = base_ctx('overview')
    ctx['cards'] = [
        {'key': k, 'title': c['title'], 'icon': c['icon'], 'count': c['model'].objects.count()}
        for k, c in SECTIONS.items()
    ]
    ctx['unread'] = ContactMessage.objects.filter(is_read=False).count()
    ctx['recent_messages'] = ContactMessage.objects.all()[:5]
    return render(request, 'dashboard/overview.html', ctx)


# ---------------- PERFIL ----------------
@staff_required
def profile_edit(request):
    obj = Profile.objects.first()
    form = ProfileForm(request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Perfil rai ho susesu!')
        return redirect('dashboard_profile')
    ctx = base_ctx('profile')
    ctx.update({'form': form, 'obj': obj})
    return render(request, 'dashboard/profile.html', ctx)


# ---------------- MENSAJEN ----------------
@staff_required
def message_list(request):
    ctx = base_ctx('messages')
    ctx['items'] = ContactMessage.objects.all()
    return render(request, 'dashboard/messages_list.html', ctx)


@staff_required
def message_detail(request, pk):
    obj = get_object_or_404(ContactMessage, pk=pk)
    if not obj.is_read:
        obj.is_read = True
        obj.save(update_fields=['is_read'])
    ctx = base_ctx('messages')
    ctx['obj'] = obj
    return render(request, 'dashboard/message_detail.html', ctx)


@staff_required
def message_delete(request, pk):
    obj = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Mensajen hamoos ona.')
        return redirect('dashboard_messages')
    ctx = base_ctx('messages')
    ctx['obj'] = obj
    return render(request, 'dashboard/message_delete.html', ctx)


# ---------------- CRUD JENÉRIKU ----------------
@staff_required
def crud_list(request, section):
    cfg = get_cfg(section)
    rows = []
    for obj in cfg['model'].objects.all():
        cells = []
        for field, _label in cfg['columns']:
            value = getattr(obj, field)
            cells.append(value if value not in (None, '') else '-')
        rows.append({'obj': obj, 'cells': cells})
    ctx = base_ctx(section)
    ctx.update({
        'cfg': cfg, 'section': section, 'rows': rows,
        'headers': [label for _field, label in cfg['columns']],
    })
    return render(request, 'dashboard/list.html', ctx)


@staff_required
def crud_form(request, section, pk=None):
    cfg = get_cfg(section)
    obj = get_object_or_404(cfg['model'], pk=pk) if pk else None
    form = cfg['form'](request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Dadus rai ho susesu!')
        return redirect('dashboard_list', section=section)
    ctx = base_ctx(section)
    ctx.update({'cfg': cfg, 'section': section, 'form': form, 'obj': obj})
    return render(request, 'dashboard/form.html', ctx)


@staff_required
def crud_delete(request, section, pk):
    cfg = get_cfg(section)
    obj = get_object_or_404(cfg['model'], pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Dadus hamoos ona.')
        return redirect('dashboard_list', section=section)
    ctx = base_ctx(section)
    ctx.update({'cfg': cfg, 'section': section, 'obj': obj})
    return render(request, 'dashboard/confirm_delete.html', ctx)