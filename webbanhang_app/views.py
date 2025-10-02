from django.shortcuts import render, get_object_or_404
from webbanhang_app.models import About, Services, Team, Portfolio, Blog

# Trang chủ
def index(request):
    return render(request, "index.html", {'title': 'Home'})

# About
def about(request):
    accAbout = About.objects.all()
    return render(request, "about.html", {
        'title': 'About Us',
        'accAbout': accAbout,
    })

def about_detail(request, pk):
    accAboutDetail = get_object_or_404(About, pk=pk)
    return render(request, "about_detail.html", {
        'title': 'About Detail',
        'accAboutDetail': accAboutDetail,
    })

# Services
def services(request):
    accSer = Services.objects.all()
    return render(request, "services.html", {
        'title': 'Services',
        'accSer': accSer,
    })

def service_detail(request, pk):
    accService = get_object_or_404(Services, pk=pk)
    otherServices = Services.objects.exclude(pk=pk)[:6]  # các service khác
    return render(request, "service_detail.html", {
        'title': 'Service Detail',
        'accService': accService,
        'otherServices': otherServices,
    })

# Team
def team(request):
    accTeam = Team.objects.all()
    return render(request, "team.html", {
        'title': 'Our Team',
        'accTeam': accTeam,
    })

def team_detail(request, pk):
    accTeamDetail = get_object_or_404(Team, pk=pk)
    otherTeam = Team.objects.exclude(pk=pk)
    return render(request, "team_detail.html", {
        'title': 'Team Detail',
        'accTeamDetail': accTeamDetail,
        'otherTeam': otherTeam,
    })

# Portfolio
def portfolio(request):
    accPortfolio = Portfolio.objects.all()
    return render(request, "portfolio.html", {
        'title': 'Portfolio',
        'accPortfolio': accPortfolio,
    })

def portfolio_detail(request, pk):
    accPortfolioDetail = get_object_or_404(Portfolio, pk=pk)
    otherPortfolios = Portfolio.objects.exclude(pk=pk)[:6]
    return render(request, "portfolio-detail.html", {
        'title': 'Portfolio Detail',
        'accPortfolioDetail': accPortfolioDetail,
        'otherPortfolios': otherPortfolios,
    })


# Contact
def contact(request):
    accTeam = Team.objects.all()
    return render(request, "contact.html", {
        'title': 'Contact',
        'accTeam': accTeam,
    })

# Blog
def blog(request):
    accBlog = Blog.objects.all()
    return render(request, "blog.html", {   # bỏ "pages/"
        'title': 'Blog',
        'accBlog': accBlog,
    })

def blog_detail(request, pk):
    accBlogDetail = get_object_or_404(Blog, pk=pk)
    otherBlogs = Blog.objects.exclude(pk=pk)[:5]
    return render(request, "blog_detail.html", {   # bỏ "pages/"
        'title': 'Blog Detail',
        'accBlogDetail': accBlogDetail,
        'otherBlogs': otherBlogs,
    })

# Product pages
def kitchen(request):
    return render(request, "product/kitchen.html", {'title': 'Kitchen'})

def tv(request):
    return render(request, "product/tv.html", {'title': 'TV'})

def laptop(request):
    return render(request, "product/laptop.html", {'title': 'Laptop'})

# Resume
def resume(request):
    return render(request, "resume.html", {'title': 'Resume'})
