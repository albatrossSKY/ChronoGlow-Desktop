/* ==========================================================================
   CHRONOBAR DESKTOP - TIME ENGINE, DRAG & DROP LAYOUT & THEME ENGINE
   ========================================================================== */

(function () {
  'use strict';

  // State & Default Config
  const defaultConfig = {
    theme: 'sunset-mountain',
    wallpaper: 'sunset',
    customWallpaperUrl: null,
    precision: 1,
    sparklesEnabled: true,
    audioEnabled: false,
    shiftStart: '09:00',
    shiftEnd: '17:00',
    excludeWeekends: true,
    goalTitle: 'PROJECT LAUNCH',
    goalStartDate: '2026-01-01',
    goalTargetDate: '2026-12-31',
    widgets: {
      year: { visible: true, orientation: 'horizontal', pos: { top: '80px', left: '80px' } },
      month: { visible: true, orientation: 'vertical', pos: { top: '80px', right: '100px', left: 'auto' } },
      workday: { visible: true, orientation: 'horizontal', pos: { bottom: '100px', left: '80px', top: 'auto' } },
      quarter: { visible: true, orientation: 'horizontal', pos: { top: '260px', left: '80px' } },
      goal: { visible: true, orientation: 'horizontal', pos: { bottom: '260px', left: '80px', top: 'auto' } }
    }
  };

  let config = JSON.parse(localStorage.getItem('chronoBarDesktopConfig')) || defaultConfig;

  // DOM Cache
  const elements = {
    body: document.body,
    wallpaper: document.getElementById('desktop-wallpaper'),
    canvas: document.getElementById('hud-canvas'),
    sidebar: document.getElementById('sidebar'),
    toggleSidebarBtn: document.getElementById('toggle-sidebar-btn'),
    closeSidebarBtn: document.getElementById('close-sidebar-btn'),
    resetPositionsBtn: document.getElementById('reset-positions-btn'),
    liveClock: document.getElementById('live-time-display'),
    saveSettingsBtn: document.getElementById('save-settings-btn'),
    customWallpaperInput: document.getElementById('custom-wallpaper-input'),

    // Widgets
    widgetYear: document.getElementById('widget-year'),
    widgetMonth: document.getElementById('widget-month'),
    widgetWorkday: document.getElementById('widget-workday'),
    widgetQuarter: document.getElementById('widget-quarter'),
    widgetGoal: document.getElementById('widget-goal'),

    // Inputs
    shiftStartInput: document.getElementById('shift-start'),
    shiftEndInput: document.getElementById('shift-end'),
    excludeWeekendsInput: document.getElementById('exclude-weekends'),
    goalNameInput: document.getElementById('goal-name-input'),
    goalStartDateInput: document.getElementById('goal-start-date'),
    goalTargetDateInput: document.getElementById('goal-target-date-input'),
    precisionSelect: document.getElementById('decimal-precision'),
    sparklesCheckbox: document.getElementById('toggle-sparkles'),
    audioCheckbox: document.getElementById('toggle-audio'),

    // Widget Toggles
    toggleYear: document.getElementById('toggle-widget-year'),
    toggleQuarter: document.getElementById('toggle-widget-quarter'),
    toggleMonth: document.getElementById('toggle-widget-month'),
    toggleWorkday: document.getElementById('toggle-widget-workday'),
    toggleGoal: document.getElementById('toggle-widget-goal')
  };

  // Month Names Array
  const monthNames = [
    "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE",
    "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"
  ];
  const shortMonthNames = [
    "JAN", "FEB", "MAR", "APR", "MAY", "JUN",
    "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"
  ];

  /* ==========================================================================
     TIME CALCULATIONS ENGINE
     ========================================================================== */

  function updateTimeHorizons() {
    const now = new Date();

    // 1. Live Header Clock
    elements.liveClock.textContent = now.toLocaleTimeString('en-US', {
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: true
    });

    const prec = parseInt(config.precision, 10);

    // ------------------------------------------------------------------------
    // YEAR PROGRESS
    // ------------------------------------------------------------------------
    const year = now.getFullYear();
    const startOfYear = new Date(year, 0, 1, 0, 0, 0, 0);
    const endOfYear = new Date(year + 1, 0, 1, 0, 0, 0, 0);
    const yearProgress = ((now - startOfYear) / (endOfYear - startOfYear)) * 100;
    
    document.getElementById('year-title').textContent = `YEAR: ${year}`;
    document.getElementById('year-subtitle-left').textContent = `YEAR ${year}`;
    document.getElementById('year-subtitle-center').textContent = `${shortMonthNames[now.getMonth()]} ${now.getDate()}`;
    document.getElementById('year-percent').textContent = `${yearProgress.toFixed(prec)}% ELAPSED`;

    setBarProgress('year', yearProgress);

    // ------------------------------------------------------------------------
    // MONTH PROGRESS
    // ------------------------------------------------------------------------
    const month = now.getMonth();
    const startOfMonth = new Date(year, month, 1, 0, 0, 0, 0);
    const endOfMonth = new Date(year, month + 1, 1, 0, 0, 0, 0);
    const totalDaysInMonth = new Date(year, month + 1, 0).getDate();
    const monthProgress = ((now - startOfMonth) / (endOfMonth - startOfMonth)) * 100;
    const currentDayOfMonth = now.getDate();

    document.getElementById('month-title').textContent = `MONTH: ${monthNames[month]}`;
    document.getElementById('month-subtag').textContent = `DAY ${currentDayOfMonth} OF ${totalDaysInMonth}`;
    document.getElementById('month-days-passed').textContent = `DAY ${currentDayOfMonth} OF ${totalDaysInMonth}`;
    document.getElementById('month-percent').textContent = `${monthProgress.toFixed(prec)}% PASSED`;

    setBarProgress('month', monthProgress);

    // ------------------------------------------------------------------------
    // QUARTER PROGRESS
    // ------------------------------------------------------------------------
    const quarterIndex = Math.floor(month / 3); // 0, 1, 2, 3
    const quarterNames = ['Q1', 'Q2', 'Q3', 'Q4'];
    const startOfQuarter = new Date(year, quarterIndex * 3, 1, 0, 0, 0, 0);
    const endOfQuarter = new Date(year, (quarterIndex + 1) * 3, 1, 0, 0, 0, 0);
    const totalQuarterDays = Math.round((endOfQuarter - startOfQuarter) / (1000 * 60 * 60 * 24));
    const currentQuarterDay = Math.floor((now - startOfQuarter) / (1000 * 60 * 60 * 24)) + 1;
    const quarterProgress = ((now - startOfQuarter) / (endOfQuarter - startOfQuarter)) * 100;

    document.getElementById('quarter-title').textContent = `QUARTER: ${quarterNames[quarterIndex]}`;
    document.getElementById('quarter-subtitle-left').textContent = `${quarterNames[quarterIndex]} ${year}`;
    document.getElementById('quarter-subtitle-center').textContent = `DAY ${currentQuarterDay} OF ${totalQuarterDays}`;
    document.getElementById('quarter-percent').textContent = `${quarterProgress.toFixed(prec)}% ELAPSED`;

    setBarProgress('quarter', quarterProgress);

    // ------------------------------------------------------------------------
    // WORKDAY / SHIFT PROGRESS
    // ------------------------------------------------------------------------
    document.getElementById('workday-time').textContent = now.toLocaleTimeString('en-US', {
      hour: 'numeric',
      minute: '2-digit',
      hour12: true
    });

    const [startH, startM] = (config.shiftStart || '09:00').split(':').map(Number);
    const [endH, endM] = (config.shiftEnd || '17:00').split(':').map(Number);

    const shiftStart = new Date(now.getFullYear(), now.getMonth(), now.getDate(), startH, startM, 0, 0);
    const shiftEnd = new Date(now.getFullYear(), now.getMonth(), now.getDate(), endH, endM, 0, 0);

    const formatShiftTime = (h, m) => {
      const d = new Date(2000, 0, 1, h, m);
      return d.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', hour12: true });
    };

    document.getElementById('workday-shift-text').textContent = `SHIFT: ${formatShiftTime(startH, startM)} - ${formatShiftTime(endH, endM)}`;

    let workdayProgress = 0;
    const isWeekend = (now.getDay() === 0 || now.getDay() === 6);

    if (isWeekend && config.excludeWeekends) {
      workdayProgress = 100;
      document.getElementById('workday-percent').textContent = `WEEKEND REST`;
    } else if (now < shiftStart) {
      workdayProgress = 0;
      document.getElementById('workday-percent').textContent = `0.0% COMPLETE`;
    } else if (now >= shiftEnd) {
      workdayProgress = 100;
      document.getElementById('workday-percent').textContent = `100% SHIFT DONE`;
    } else {
      workdayProgress = ((now - shiftStart) / (shiftEnd - shiftStart)) * 100;
      document.getElementById('workday-percent').textContent = `${workdayProgress.toFixed(prec)}% COMPLETE`;
    }

    setBarProgress('workday', workdayProgress);

    // ------------------------------------------------------------------------
    // CUSTOM GOAL / COUNTDOWN
    // ------------------------------------------------------------------------
    const goalTitle = config.goalTitle || 'PROJECT LAUNCH';
    const startDate = new Date(config.goalStartDate || `${year}-01-01`);
    const targetDate = new Date(config.goalTargetDate || `${year}-12-31`);

    document.getElementById('goal-title').textContent = goalTitle.toUpperCase();
    
    const formattedTarget = targetDate.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
    document.getElementById('goal-target-date').textContent = `TARGET: ${formattedTarget.toUpperCase()}`;

    let goalProgress = 0;
    const totalGoalDuration = targetDate - startDate;
    const diffDays = Math.ceil((targetDate - now) / (1000 * 60 * 60 * 24));

    if (totalGoalDuration > 0) {
      goalProgress = Math.min(100, Math.max(0, ((now - startDate) / totalGoalDuration) * 100));
    }

    if (diffDays <= 0) {
      document.getElementById('goal-days-left').textContent = `GOAL REACHED!`;
    } else {
      document.getElementById('goal-days-left').textContent = `${diffDays} DAYS REMAINING`;
    }

    document.getElementById('goal-percent').textContent = `${goalProgress.toFixed(prec)}% COMPLETED`;
    setBarProgress('goal', goalProgress);
  }

  function setBarProgress(widgetId, percent) {
    const fillEl = document.getElementById(`${widgetId}-bar-fill`);
    if (!fillEl) return;

    const widget = document.getElementById(`widget-${widgetId}`);
    const isVertical = widget && widget.classList.contains('widget-vertical');

    const rounded = Math.min(100, Math.max(0, percent));

    if (isVertical) {
      fillEl.style.height = `${rounded}%`;
      fillEl.style.width = '100%';
    } else {
      fillEl.style.width = `${rounded}%`;
      fillEl.style.height = '100%';
    }
  }

  /* ==========================================================================
     WIDGET ORIENTATION & DRAG-AND-DROP ENGINE
     ========================================================================== */

  window.toggleWidgetOrientation = function (widgetId) {
    const widget = document.getElementById(`widget-${widgetId}`);
    if (!widget) return;

    const barContainer = widget.querySelector('.bar-container');

    if (widget.classList.contains('widget-horizontal')) {
      // Switch to Vertical
      widget.classList.remove('widget-horizontal');
      widget.classList.add('widget-vertical');

      barContainer.classList.remove('horizontal');
      barContainer.classList.add('vertical');

      config.widgets[widgetId].orientation = 'vertical';
    } else {
      // Switch to Horizontal
      widget.classList.remove('widget-vertical');
      widget.classList.add('widget-horizontal');

      barContainer.classList.remove('vertical');
      barContainer.classList.add('horizontal');

      config.widgets[widgetId].orientation = 'horizontal';
    }

    // Clear explicit fixed width/height inline style overrides from drag
    widget.style.width = '';
    widget.style.height = '';

    updateTimeHorizons();
    saveConfig();
  };

  function initDragAndDrop() {
    const widgets = document.querySelectorAll('.progress-widget');

    widgets.forEach((widget) => {
      let isDragging = false;
      let startX, startY, initialLeft, initialTop;

      widget.addEventListener('mousedown', (e) => {
        // Ignore if clicking on interactive buttons
        if (e.target.closest('button')) return;

        isDragging = true;
        widget.style.transition = 'none';

        const rect = widget.getBoundingClientRect();
        startX = e.clientX;
        startY = e.clientY;
        initialLeft = rect.left;
        initialTop = rect.top;

        // Reset right/bottom position constraints to avoid snapping
        widget.style.right = 'auto';
        widget.style.bottom = 'auto';
        widget.style.left = `${initialLeft}px`;
        widget.style.top = `${initialTop}px`;

        document.addEventListener('mousemove', onMouseMove);
        document.addEventListener('mouseup', onMouseUp);
      });

      function onMouseMove(e) {
        if (!isDragging) return;

        const dx = e.clientX - startX;
        const dy = e.clientY - startY;

        let newLeft = initialLeft + dx;
        let newTop = initialTop + dy;

        // Boundary snapping
        const canvasRect = elements.canvas.getBoundingClientRect();
        newLeft = Math.max(10, Math.min(newLeft, canvasRect.width - widget.offsetWidth - 10));
        newTop = Math.max(60, Math.min(newTop, canvasRect.height - widget.offsetHeight - 10));

        widget.style.left = `${newLeft}px`;
        widget.style.top = `${newTop}px`;
      }

      function onMouseUp() {
        if (!isDragging) return;
        isDragging = false;

        widget.style.transition = '';

        const widgetId = widget.getAttribute('data-widget-id');
        if (widgetId && config.widgets[widgetId]) {
          config.widgets[widgetId].pos = {
            top: widget.style.top,
            left: widget.style.left,
            right: 'auto',
            bottom: 'auto'
          };
          saveConfig();
        }

        document.removeEventListener('mousemove', onMouseMove);
        document.removeEventListener('mouseup', onMouseUp);
      }
    });
  }

  /* ==========================================================================
     SIDEBAR & PREFERENCES ENGINE
     ========================================================================== */

  function applyConfig() {
    // 1. Theme Class
    elements.body.className = `theme-${config.theme}`;

    // 2. Theme Picker Active State
    document.querySelectorAll('.theme-option').forEach(btn => {
      btn.classList.toggle('active', btn.getAttribute('data-theme') === config.theme);
    });

    // 3. Wallpaper Background
    if (config.customWallpaperUrl) {
      elements.wallpaper.style.backgroundImage = `url("${config.customWallpaperUrl}")`;
    } else {
      elements.wallpaper.className = `desktop-wallpaper wallpaper-${config.wallpaper}`;
      elements.wallpaper.style.backgroundImage = '';
    }

    document.querySelectorAll('.wallpaper-btn').forEach(btn => {
      btn.classList.toggle('active', btn.getAttribute('data-wallpaper') === config.wallpaper && !config.customWallpaperUrl);
    });

    // 4. Form Inputs Sync
    elements.shiftStartInput.value = config.shiftStart || '09:00';
    elements.shiftEndInput.value = config.shiftEnd || '17:00';
    elements.excludeWeekendsInput.checked = config.excludeWeekends;
    elements.goalNameInput.value = config.goalTitle || 'PROJECT LAUNCH';
    elements.goalStartDateInput.value = config.goalStartDate || '2026-01-01';
    elements.goalTargetDateInput.value = config.goalTargetDate || '2026-12-31';
    elements.precisionSelect.value = config.precision;
    elements.sparklesCheckbox.checked = config.sparklesEnabled;
    elements.audioCheckbox.checked = config.audioEnabled;

    // 5. Sparkles Display
    elements.body.classList.toggle('disable-sparkles', !config.sparklesEnabled);

    // 6. Widget Visibility & Positions
    const widgetMap = {
      year: elements.widgetYear,
      month: elements.widgetMonth,
      workday: elements.widgetWorkday,
      quarter: elements.widgetQuarter,
      goal: elements.widgetGoal
    };

    const toggleMap = {
      year: elements.toggleYear,
      quarter: elements.toggleQuarter,
      month: elements.toggleMonth,
      workday: elements.toggleWorkday,
      goal: elements.toggleGoal
    };

    Object.keys(widgetMap).forEach(key => {
      const widgetEl = widgetMap[key];
      const widgetConf = config.widgets[key];
      const toggleEl = toggleMap[key];

      if (!widgetEl || !widgetConf) return;

      // Visibility
      widgetEl.style.display = widgetConf.visible ? 'flex' : 'none';
      if (toggleEl) toggleEl.checked = widgetConf.visible;

      // Orientation
      if (widgetConf.orientation === 'vertical') {
        widgetEl.classList.remove('widget-horizontal');
        widgetEl.classList.add('widget-vertical');
        widgetEl.querySelector('.bar-container').classList.remove('horizontal');
        widgetEl.querySelector('.bar-container').classList.add('vertical');
      } else {
        widgetEl.classList.remove('widget-vertical');
        widgetEl.classList.add('widget-horizontal');
        widgetEl.querySelector('.bar-container').classList.remove('vertical');
        widgetEl.querySelector('.bar-container').classList.add('horizontal');
      }

      // Positions
      if (widgetConf.pos) {
        if (widgetConf.pos.top !== undefined) widgetEl.style.top = widgetConf.pos.top;
        if (widgetConf.pos.left !== undefined) widgetEl.style.left = widgetConf.pos.left;
        if (widgetConf.pos.right !== undefined) widgetEl.style.right = widgetConf.pos.right;
        if (widgetConf.pos.bottom !== undefined) widgetEl.style.bottom = widgetConf.pos.bottom;
      }
    });

    updateTimeHorizons();
  }

  function saveConfig() {
    localStorage.setItem('chronoBarDesktopConfig', JSON.stringify(config));
  }

  function bindEvents() {
    // Sidebar Open/Close
    elements.toggleSidebarBtn.addEventListener('click', () => {
      elements.sidebar.classList.add('open');
    });

    elements.closeSidebarBtn.addEventListener('click', () => {
      elements.sidebar.classList.remove('open');
    });

    // Reset Layout Positions
    elements.resetPositionsBtn.addEventListener('click', () => {
      config.widgets = JSON.parse(JSON.stringify(defaultConfig.widgets));
      saveConfig();
      applyConfig();
    });

    // Theme Picker Event
    document.querySelectorAll('.theme-option').forEach(btn => {
      btn.addEventListener('click', () => {
        config.theme = btn.getAttribute('data-theme');
        applyConfig();
        saveConfig();
      });
    });

    // Wallpaper Switcher Event
    document.querySelectorAll('.wallpaper-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        config.wallpaper = btn.getAttribute('data-wallpaper');
        config.customWallpaperUrl = null;
        applyConfig();
        saveConfig();
      });
    });

    // Custom Wallpaper Upload
    elements.customWallpaperInput.addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = (event) => {
          config.customWallpaperUrl = event.target.result;
          applyConfig();
          saveConfig();
        };
        reader.readAsDataURL(file);
      }
    });

    // Widget Toggle Checkboxes
    const toggleMap = {
      year: elements.toggleYear,
      quarter: elements.toggleQuarter,
      month: elements.toggleMonth,
      workday: elements.toggleWorkday,
      goal: elements.toggleGoal
    };

    Object.keys(toggleMap).forEach(key => {
      const checkbox = toggleMap[key];
      if (checkbox) {
        checkbox.addEventListener('change', (e) => {
          config.widgets[key].visible = e.target.checked;
          applyConfig();
          saveConfig();
        });
      }
    });

    // Save Settings Button
    elements.saveSettingsBtn.addEventListener('click', () => {
      config.shiftStart = elements.shiftStartInput.value;
      config.shiftEnd = elements.shiftEndInput.value;
      config.excludeWeekends = elements.excludeWeekendsInput.checked;
      config.goalTitle = elements.goalNameInput.value;
      config.goalStartDate = elements.goalStartDateInput.value;
      config.goalTargetDate = elements.goalTargetDateInput.value;
      config.precision = elements.precisionSelect.value;
      config.sparklesEnabled = elements.sparklesCheckbox.checked;
      config.audioEnabled = elements.audioCheckbox.checked;

      applyConfig();
      saveConfig();
      elements.sidebar.classList.remove('open');
    });
  }

  /* ==========================================================================
     INITIALIZATION & LOOP
     ========================================================================== */

  function init() {
    applyConfig();
    initDragAndDrop();
    bindEvents();

    // High frequency tick loop (every 100ms) for smooth live sub-second progress
    setInterval(updateTimeHorizons, 100);
  }

  // Run on DOM Ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();
