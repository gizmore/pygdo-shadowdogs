from unittest import TestCase
from unittest.mock import Mock, patch

from gdo.base.Application import Application
from gdo.base.Render import Mode
from gdo.shadowdogs.module_shadowdogs import module_shadowdogs


class NavigationTest(TestCase):
    def test_title_link_requires_shadowdogs_as_main_module(self):
        module = module_shadowdogs()
        for main in ('shadowdogs', 'gdo_website', 'core'):
            with self.subTest(main=main):
                page = Mock()
                with (patch.object(Application, 'config', side_effect=lambda key, default=None:
                                   main if key == 'core.main_module' else default),
                      patch.object(Application, 'get_mode', return_value=Mode.render_html),
                      patch('gdo.shadowdogs.module_shadowdogs.href', return_value='/shadowdogs.welcome.html')):
                    module.gdo_init_sidebar(page)
                if main == 'shadowdogs':
                    page._title_bar.add_field.assert_called_once()
                    self.assertEqual('/shadowdogs.welcome.html', page._title_bar.add_field.call_args.args[0].get_href())
                else:
                    page._title_bar.add_field.assert_not_called()
