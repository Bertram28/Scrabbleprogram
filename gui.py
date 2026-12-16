# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 4.2.1-0-g80c4cb6)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc

import gettext
_ = gettext.gettext

###########################################################################
## Class MainFrame
###########################################################################

class MainFrame ( wx.Frame ):

    def __init__( self, parent ):
        wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = _(u"Scrabble program"), pos = wx.DefaultPosition, size = wx.Size( 1000,600 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

        self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )
        self.SetBackgroundColour( wx.SystemSettings.GetColour( wx.SYS_COLOUR_APPWORKSPACE ) )

        bSizer1 = wx.BoxSizer( wx.VERTICAL )

        bSizer3 = wx.BoxSizer( wx.HORIZONTAL )

        self.btn_check = wx.Button( self, wx.ID_ANY, _(u"Tjek Ord"), wx.DefaultPosition, wx.DefaultSize, 0 )
        bSizer3.Add( self.btn_check, 0, wx.ALL, 5 )

        self.txt_word = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        bSizer3.Add( self.txt_word, 0, wx.ALL, 5 )

        self.lbl_result = wx.StaticText( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.lbl_result.Wrap( -1 )

        bSizer3.Add( self.lbl_result, 0, wx.ALL, 5 )


        bSizer1.Add( bSizer3, 1, wx.EXPAND, 5 )

        bSizer4 = wx.BoxSizer( wx.HORIZONTAL )

        self.spiller1 = wx.StaticText( self, wx.ID_ANY, _(u"Spiller 1 point"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.spiller1.Wrap( -1 )

        bSizer4.Add( self.spiller1, 0, wx.ALL, 5 )

        self.spiller1point = wx.StaticText( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.spiller1point.Wrap( -1 )

        bSizer4.Add( self.spiller1point, 0, wx.ALL, 5 )

        self.m_staticText3 = wx.StaticText( self, wx.ID_ANY, _(u"Spiller 2 point"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText3.Wrap( -1 )

        bSizer4.Add( self.m_staticText3, 0, wx.ALL, 5 )

        self.spiller2point = wx.StaticText( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
        self.spiller2point.Wrap( -1 )

        bSizer4.Add( self.spiller2point, 0, wx.ALL, 5 )


        bSizer1.Add( bSizer4, 2, wx.EXPAND, 5 )

        bSizer2 = wx.BoxSizer( wx.VERTICAL )

        self.Afslutknap = wx.Button( self, wx.ID_ANY, _(u"Afslut"), wx.DefaultPosition, wx.DefaultSize, 0 )
        bSizer2.Add( self.Afslutknap, 0, wx.ALL, 5 )


        bSizer1.Add( bSizer2, 0, wx.EXPAND, 5 )


        self.SetSizer( bSizer1 )
        self.Layout()
        self.m_menubar1 = wx.MenuBar( 0 )
        self.m_files = wx.Menu()
        self.m_dropdown1 = wx.MenuItem( self.m_files, wx.ID_ANY, _(u"New"), wx.EmptyString, wx.ITEM_NORMAL )
        self.m_files.Append( self.m_dropdown1 )

        self.m_dropdown2 = wx.MenuItem( self.m_files, wx.ID_ANY, _(u"MyMenuItem"), wx.EmptyString, wx.ITEM_NORMAL )
        self.m_files.Append( self.m_dropdown2 )

        self.m_menubar1.Append( self.m_files, _(u"Files") )

        self.SetMenuBar( self.m_menubar1 )


        self.Centre( wx.BOTH )

        # Connect Events
        self.btn_check.Bind( wx.EVT_BUTTON, self.on_check )
        self.Afslutknap.Bind( wx.EVT_BUTTON, self.afslut )

    def __del__( self ):
        pass


    # Virtual event handlers, override them in your derived class
    def on_check( self, event ):
        event.Skip()

    def afslut( self, event ):
        event.Skip()


