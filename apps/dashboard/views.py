from django.shortcuts import render


def home(request):
    """
    Render the CareerAI landing page.
    """

    return render(
        request,
        "home.html"
    )

# Create your views here.
