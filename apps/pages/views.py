from django.views.generic import TemplateView


class HomeView(TemplateView):
    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Temporary list, replaced by real countries from the database in Phase 1
        context["destinations"] = [
            ("🇩🇪", "Germany"), ("🇬🇧", "United Kingdom"), ("🇫🇷", "France"),
            ("🇹🇷", "Türkiye"), ("🇭🇺", "Hungary"), ("🇮🇹", "Italy"),
            ("🇳🇱", "Netherlands"), ("🇰🇷", "South Korea"), ("🇯🇵", "Japan"),
            ("🇨🇦", "Canada"), ("🇺🇸", "United States"), ("🇪🇺", "Erasmus Mundus"),
        ]
        return context